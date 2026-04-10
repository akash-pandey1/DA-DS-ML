# 🔥 MERN Stack — 50 Advanced Questions with Code Examples

> Deep-dive into production-grade patterns, performance, security, and scalability.

---

## 📦 TABLE OF CONTENTS

| Section | Questions |
|---------|-----------|
| [Advanced MongoDB](#-advanced-mongodb) | Q1 – Q10 |
| [Advanced Express.js](#-advanced-expressjs) | Q11 – Q20 |
| [Advanced React.js](#-advanced-reactjs) | Q21 – Q35 |
| [Advanced Node.js](#-advanced-nodejs) | Q36 – Q45 |
| [Production & Architecture](#-production--architecture) | Q46 – Q50 |

---

## 🍃 Advanced MongoDB

### Q1. How do you implement transactions in MongoDB with Mongoose?

Transactions ensure atomicity — either all operations succeed or all are rolled back.

```javascript
const mongoose = require('mongoose');

async function transferFunds(fromId, toId, amount) {
  const session = await mongoose.startSession();
  session.startTransaction();

  try {
    const sender = await Account.findById(fromId).session(session);
    const receiver = await Account.findById(toId).session(session);

    if (!sender || !receiver) throw new Error('Account not found');
    if (sender.balance < amount) throw new Error('Insufficient funds');

    await Account.findByIdAndUpdate(
      fromId,
      { $inc: { balance: -amount } },
      { session, new: true }
    );

    await Account.findByIdAndUpdate(
      toId,
      { $inc: { balance: amount } },
      { session, new: true }
    );

    // Log transaction
    await Transaction.create([{
      from: fromId, to: toId, amount, status: 'success'
    }], { session });

    await session.commitTransaction();
    console.log('Transfer committed ✅');
  } catch (error) {
    await session.abortTransaction();
    console.error('Transfer rolled back ❌', error.message);
    throw error;
  } finally {
    session.endSession();
  }
}
```

---

### Q2. How do you implement full-text search and geospatial queries in MongoDB?

```javascript
// ── Full-Text Search ──────────────────────────────────────
const articleSchema = new mongoose.Schema({
  title:   String,
  content: String,
  tags:    [String]
});

// Compound text index
articleSchema.index({ title: 'text', content: 'text', tags: 'text' }, {
  weights: { title: 10, tags: 5, content: 1 } // title matches rank higher
});

const Article = mongoose.model('Article', articleSchema);

// Search with score
const results = await Article.find(
  { $text: { $search: 'mongodb performance indexing' } },
  { score: { $meta: 'textScore' } }
).sort({ score: { $meta: 'textScore' } }).limit(10);


// ── Geospatial Queries ────────────────────────────────────
const placeSchema = new mongoose.Schema({
  name:     String,
  location: {
    type:        { type: String, enum: ['Point'], default: 'Point' },
    coordinates: [Number]  // [longitude, latitude]
  }
});

placeSchema.index({ location: '2dsphere' }); // Required for geo queries
const Place = mongoose.model('Place', placeSchema);

// Find places within 5km of a point
const nearby = await Place.find({
  location: {
    $near: {
      $geometry:    { type: 'Point', coordinates: [77.2090, 28.6139] }, // Delhi
      $maxDistance: 5000  // 5 km in meters
    }
  }
});

// Find places within a polygon
const inArea = await Place.find({
  location: {
    $geoWithin: {
      $polygon: [[77.0, 28.5], [77.5, 28.5], [77.5, 28.9], [77.0, 28.9]]
    }
  }
});
```

---

### Q3. How do you build a complex aggregation pipeline with lookups and facets?

```javascript
const orderStats = await Order.aggregate([
  // Stage 1: Filter last 30 days
  { $match: { createdAt: { $gte: new Date(Date.now() - 30 * 86400000) } } },

  // Stage 2: Join with users collection
  { $lookup: {
    from:         'users',
    localField:   'userId',
    foreignField: '_id',
    as:           'user'
  }},
  { $unwind: '$user' },

  // Stage 3: Join with products
  { $lookup: {
    from:     'products',
    let:      { productIds: '$items.productId' },
    pipeline: [
      { $match: { $expr: { $in: ['$_id', '$$productIds'] } } },
      { $project: { name: 1, category: 1, price: 1 } }
    ],
    as: 'products'
  }},

  // Stage 4: Faceted summary (parallel branches)
  { $facet: {
    byStatus: [
      { $group: { _id: '$status', count: { $sum: 1 }, total: { $sum: '$total' } } }
    ],
    byDay: [
      { $group: {
        _id: { $dateToString: { format: '%Y-%m-%d', date: '$createdAt' } },
        orders: { $sum: 1 },
        revenue: { $sum: '$total' }
      }},
      { $sort: { _id: 1 } }
    ],
    topCustomers: [
      { $group: { _id: '$userId', name: { $first: '$user.name' }, spent: { $sum: '$total' } } },
      { $sort: { spent: -1 } },
      { $limit: 5 }
    ]
  }}
]);

console.log(orderStats[0].byStatus);
console.log(orderStats[0].topCustomers);
```

---

### Q4. How do you implement change streams for real-time data in MongoDB?

```javascript
const mongoose = require('mongoose');
const Order = require('./models/Order');

async function watchOrders() {
  // Watch entire collection for changes
  const changeStream = Order.watch([
    { $match: { operationType: { $in: ['insert', 'update'] } } }
  ], { fullDocument: 'updateLookup' });

  changeStream.on('change', async (change) => {
    console.log('Change detected:', change.operationType);

    if (change.operationType === 'insert') {
      const order = change.fullDocument;
      // Notify via WebSocket, email, etc.
      await notifyAdmin(`New order: ${order._id} — $${order.total}`);
    }

    if (change.operationType === 'update') {
      const updatedOrder = change.fullDocument;
      if (updatedOrder.status === 'shipped') {
        await sendShippingEmail(updatedOrder.userId, updatedOrder._id);
      }
    }
  });

  changeStream.on('error', (err) => {
    console.error('Change stream error:', err);
    // Reconnect logic here
  });

  // Close stream when app shuts down
  process.on('SIGINT', async () => {
    await changeStream.close();
    process.exit(0);
  });
}

watchOrders();
```

---

### Q5. How do you optimize MongoDB performance with explain() and indexes?

```javascript
// ── Analyze query performance ──────────────────────────────
const explanation = await User.find({ email: 'alice@example.com' })
  .explain('executionStats');

console.log('Winning plan:', explanation.queryPlanner.winningPlan);
console.log('Docs examined:', explanation.executionStats.totalDocsExamined);
console.log('Keys examined:', explanation.executionStats.totalKeysExamined);
console.log('Execution time:', explanation.executionStats.executionTimeMillis, 'ms');
// Goal: totalKeysExamined ≈ nReturned (index used efficiently)

// ── Index strategies ──────────────────────────────────────
const orderSchema = new mongoose.Schema({
  userId:    { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
  status:    String,
  total:     Number,
  createdAt: { type: Date, default: Date.now }
});

// Compound index — order matters! (ESR rule: Equality → Sort → Range)
orderSchema.index({ userId: 1, status: 1, createdAt: -1 });

// Partial index — only index active users (saves space)
orderSchema.index(
  { email: 1 },
  { partialFilterExpression: { status: { $in: ['active', 'pending'] } } }
);

// TTL index — auto-delete expired sessions after 24h
const sessionSchema = new mongoose.Schema({
  token:     String,
  createdAt: { type: Date, default: Date.now, expires: 86400 } // seconds
});

// Covered query — all fields in index, no document fetch needed
orderSchema.index({ userId: 1, total: 1, status: 1 });
const covered = await Order.find({ userId: id })
  .select('total status -_id')  // Only indexed fields
  .lean();                       // Skip Mongoose hydration
```

---

### Q6. How do you implement data validation with Mongoose and Joi?

```javascript
const Joi = require('joi'); // npm install joi
const mongoose = require('mongoose');

// ── Mongoose schema-level validation ─────────────────────
const productSchema = new mongoose.Schema({
  name:     { type: String, required: [true, 'Name is required'], trim: true, minlength: 2, maxlength: 100 },
  price:    { type: Number, required: true, min: [0, 'Price cannot be negative'] },
  category: { type: String, enum: { values: ['electronics', 'clothing', 'food'], message: '{VALUE} is not a valid category' } },
  tags:     { type: [String], validate: {
    validator: v => v.length <= 10,
    message:   'Cannot have more than 10 tags'
  }},
  sku: {
    type: String,
    validate: {
      validator: async function(v) {
        const count = await Product.countDocuments({ sku: v, _id: { $ne: this._id } });
        return count === 0;
      },
      message: 'SKU already exists'
    }
  }
});

// ── Joi request-level validation (Express middleware) ─────
const productValidationSchema = Joi.object({
  name:     Joi.string().min(2).max(100).required(),
  price:    Joi.number().min(0).required(),
  category: Joi.string().valid('electronics', 'clothing', 'food').required(),
  tags:     Joi.array().items(Joi.string()).max(10),
  sku:      Joi.string().alphanum().uppercase().required()
});

// Validation middleware factory
const validate = (schema) => (req, res, next) => {
  const { error, value } = schema.validate(req.body, { abortEarly: false });
  if (error) {
    const messages = error.details.map(d => d.message);
    return res.status(422).json({ errors: messages });
  }
  req.body = value; // Use sanitized value
  next();
};

app.post('/api/products', validate(productValidationSchema), createProduct);
```

---

### Q7. How do you implement soft deletes and audit trails in Mongoose?

```javascript
// ── Soft Delete Plugin ────────────────────────────────────
function softDeletePlugin(schema) {
  schema.add({
    deletedAt: { type: Date, default: null },
    deletedBy: { type: mongoose.Schema.Types.ObjectId, ref: 'User', default: null }
  });

  // Override find to exclude deleted docs by default
  schema.pre(/^find/, function (next) {
    if (!this.getQuery()._includeDeleted) {
      this.where({ deletedAt: null });
    }
    next();
  });

  schema.methods.softDelete = async function (userId) {
    this.deletedAt = new Date();
    this.deletedBy = userId;
    return this.save();
  };

  schema.methods.restore = async function () {
    this.deletedAt = null;
    this.deletedBy = null;
    return this.save();
  };

  schema.statics.findWithDeleted = function (query) {
    return this.find({ ...query, _includeDeleted: true });
  };
}

// ── Audit Trail Plugin ────────────────────────────────────
function auditPlugin(schema) {
  schema.add({
    createdBy: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
    updatedBy: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
    __v: { type: Number, select: false }
  });

  schema.pre('save', function (next) {
    if (this.isNew) this.createdBy = this._currentUser;
    else            this.updatedBy = this._currentUser;
    next();
  });
}

// Apply plugins globally
mongoose.plugin(softDeletePlugin);
mongoose.plugin(auditPlugin);
```

---

### Q8. How do you implement cursor-based pagination in MongoDB?

```javascript
// ── Offset pagination (simple but slow on large datasets) ──
async function offsetPaginate(page = 1, limit = 20) {
  const skip = (page - 1) * limit;
  const [data, total] = await Promise.all([
    Post.find().sort({ createdAt: -1 }).skip(skip).limit(limit).lean(),
    Post.countDocuments()
  ]);
  return { data, page, limit, total, pages: Math.ceil(total / limit) };
}

// ── Cursor-based pagination (efficient for large datasets) ──
async function cursorPaginate(cursor = null, limit = 20) {
  const query = cursor
    ? { _id: { $lt: mongoose.Types.ObjectId(cursor) } }
    : {};

  const data = await Post
    .find(query)
    .sort({ _id: -1 })
    .limit(limit + 1)  // Fetch one extra to check hasNextPage
    .lean();

  const hasNextPage = data.length > limit;
  if (hasNextPage) data.pop(); // Remove the extra item

  const nextCursor = hasNextPage ? data[data.length - 1]._id : null;

  return { data, nextCursor, hasNextPage };
}

// API endpoint
app.get('/api/posts', async (req, res) => {
  const { cursor, limit = 20 } = req.query;
  const result = await cursorPaginate(cursor, Number(limit));
  res.json(result);
});
```

---

### Q9. How do you implement multi-tenancy in MongoDB?

```javascript
// Strategy 1: Shared collection with tenantId field
const documentSchema = new mongoose.Schema({
  tenantId: { type: String, required: true, index: true },
  title:    String,
  content:  String
});

// Compound index for efficient tenant queries
documentSchema.index({ tenantId: 1, createdAt: -1 });

// Middleware to auto-scope all queries
documentSchema.pre(/^find|^update|^delete|^count/, function (next) {
  if (!this.getQuery().tenantId) {
    return next(new Error('tenantId is required for all queries'));
  }
  next();
});

// Tenant-aware service
class DocumentService {
  constructor(tenantId) {
    this.tenantId = tenantId;
  }

  async findAll(filter = {}) {
    return Document.find({ ...filter, tenantId: this.tenantId });
  }

  async create(data) {
    return Document.create({ ...data, tenantId: this.tenantId });
  }
}

// Middleware to attach tenant service
app.use((req, res, next) => {
  const tenantId = req.headers['x-tenant-id'] || req.user?.tenantId;
  if (!tenantId) return res.status(400).json({ message: 'Tenant ID required' });
  req.docService = new DocumentService(tenantId);
  next();
});

// Strategy 2: Separate databases per tenant
async function getTenantConnection(tenantId) {
  const uri = `mongodb://localhost:27017/tenant_${tenantId}`;
  return mongoose.createConnection(uri);
}
```

---

### Q10. How do you implement data seeding and migrations?

```javascript
// ── Seeder ────────────────────────────────────────────────
// scripts/seed.js
const mongoose = require('mongoose');
const { faker } = require('@faker-js/faker'); // npm install @faker-js/faker

async function seed() {
  await mongoose.connect(process.env.MONGO_URI);

  // Clear existing data
  await User.deleteMany({});
  await Post.deleteMany({});

  // Seed users
  const users = await User.insertMany(
    Array.from({ length: 50 }, () => ({
      name:      faker.person.fullName(),
      email:     faker.internet.email(),
      avatar:    faker.image.avatar(),
      role:      faker.helpers.arrayElement(['user', 'admin']),
      createdAt: faker.date.past()
    }))
  );

  // Seed posts referencing users
  await Post.insertMany(
    Array.from({ length: 200 }, () => ({
      title:   faker.lorem.sentence(),
      content: faker.lorem.paragraphs(3),
      author:  faker.helpers.arrayElement(users)._id,
      tags:    faker.helpers.arrayElements(['js', 'node', 'react', 'mongodb'], 2)
    }))
  );

  console.log('Database seeded ✅');
  await mongoose.disconnect();
}

// ── Migration ─────────────────────────────────────────────
// scripts/migrations/001_add_slug_to_posts.js
async function up() {
  const posts = await Post.find({ slug: { $exists: false } });
  const ops = posts.map(post => ({
    updateOne: {
      filter: { _id: post._id },
      update: { $set: { slug: post.title.toLowerCase().replace(/\s+/g, '-') } }
    }
  }));
  await Post.bulkWrite(ops);
  console.log(`Migrated ${ops.length} posts`);
}

async function down() {
  await Post.updateMany({}, { $unset: { slug: '' } });
}

module.exports = { up, down };
```

---

## ⚡ Advanced Express.js

### Q11. How do you implement rate limiting and security hardening?

```javascript
const rateLimit  = require('express-rate-limit');   // npm install express-rate-limit
const helmet     = require('helmet');               // npm install helmet
const mongoStore = require('rate-limit-mongo');     // npm install rate-limit-mongo
const xss        = require('xss-clean');            // npm install xss-clean
const hpp        = require('hpp');                  // npm install hpp

// Security headers
app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      scriptSrc:  ["'self'", "'unsafe-inline'"],
      styleSrc:   ["'self'", 'https://fonts.googleapis.com'],
      imgSrc:     ["'self'", 'data:', 'https:'],
    }
  }
}));

// General rate limiter
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100,
  message: { error: 'Too many requests, please try again later.' },
  standardHeaders: true,
  store: new mongoStore({ uri: process.env.MONGO_URI, collectionName: 'rateLimits' })
});

// Strict limiter for auth endpoints
const authLimiter = rateLimit({
  windowMs: 60 * 60 * 1000, // 1 hour
  max: 10,
  skipSuccessfulRequests: true, // Only count failed attempts
  message: { error: 'Too many login attempts. Account temporarily locked.' }
});

app.use('/api/', limiter);
app.use('/api/auth/login',    authLimiter);
app.use('/api/auth/register', authLimiter);

// Data sanitization
app.use(xss());         // Sanitize XSS in body/query/params
app.use(hpp());         // Prevent HTTP parameter pollution

// Prevent NoSQL injection
const mongoSanitize = require('express-mongo-sanitize'); // npm install express-mongo-sanitize
app.use(mongoSanitize({ replaceWith: '_' }));
```

---

### Q12. How do you implement Role-Based Access Control (RBAC)?

```javascript
// ── Permission definitions ────────────────────────────────
const PERMISSIONS = {
  READ_USERS:    'read:users',
  MANAGE_USERS:  'manage:users',
  READ_POSTS:    'read:posts',
  MANAGE_POSTS:  'manage:posts',
  ADMIN:         'admin:all'
};

const ROLE_PERMISSIONS = {
  viewer: [PERMISSIONS.READ_POSTS],
  editor: [PERMISSIONS.READ_POSTS, PERMISSIONS.MANAGE_POSTS, PERMISSIONS.READ_USERS],
  admin:  Object.values(PERMISSIONS)
};

// ── Authorization middleware factory ──────────────────────
const authorize = (...requiredPermissions) => (req, res, next) => {
  if (!req.user) return res.status(401).json({ message: 'Not authenticated' });

  const userPermissions = ROLE_PERMISSIONS[req.user.role] || [];
  const hasPermission = requiredPermissions.every(p =>
    userPermissions.includes(p) || userPermissions.includes(PERMISSIONS.ADMIN)
  );

  if (!hasPermission) {
    return res.status(403).json({
      message: `Forbidden: requires ${requiredPermissions.join(', ')}`
    });
  }
  next();
};

// ── Route usage ───────────────────────────────────────────
app.get('/api/users',       protect, authorize('read:users'),   getUsers);
app.post('/api/users',      protect, authorize('manage:users'), createUser);
app.delete('/api/users/:id',protect, authorize('admin:all'),    deleteUser);

// ── Resource ownership check ──────────────────────────────
const isOwnerOrAdmin = (resourceModel) => async (req, res, next) => {
  const resource = await resourceModel.findById(req.params.id);
  if (!resource) return res.status(404).json({ message: 'Not found' });

  const isOwner = resource.author?.toString() === req.user.id;
  const isAdmin = req.user.role === 'admin';

  if (!isOwner && !isAdmin) {
    return res.status(403).json({ message: 'Access denied: not your resource' });
  }

  req.resource = resource;
  next();
};

app.put('/api/posts/:id',    protect, isOwnerOrAdmin(Post), updatePost);
app.delete('/api/posts/:id', protect, isOwnerOrAdmin(Post), deletePost);
```

---

### Q13. How do you implement refresh token rotation with JWT?

```javascript
const jwt    = require('jsonwebtoken');
const crypto = require('crypto');

// ── Token generation ──────────────────────────────────────
const generateTokens = (userId) => {
  const accessToken = jwt.sign(
    { id: userId },
    process.env.JWT_SECRET,
    { expiresIn: '15m' }  // Short-lived
  );

  const refreshToken = crypto.randomBytes(64).toString('hex');
  return { accessToken, refreshToken };
};

// ── Login ─────────────────────────────────────────────────
app.post('/api/auth/login', async (req, res) => {
  const user = await User.findOne({ email: req.body.email });
  if (!user || !await bcrypt.compare(req.body.password, user.password)) {
    return res.status(401).json({ message: 'Invalid credentials' });
  }

  const { accessToken, refreshToken } = generateTokens(user._id);

  // Store hashed refresh token in DB with expiry
  user.refreshToken      = crypto.createHash('sha256').update(refreshToken).digest('hex');
  user.refreshTokenExpiry = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000); // 7 days
  await user.save();

  // Send refresh token as httpOnly cookie
  res.cookie('refreshToken', refreshToken, {
    httpOnly: true, secure: true, sameSite: 'strict', maxAge: 7 * 24 * 60 * 60 * 1000
  });
  res.json({ accessToken });
});

// ── Token refresh ─────────────────────────────────────────
app.post('/api/auth/refresh', async (req, res) => {
  const { refreshToken } = req.cookies;
  if (!refreshToken) return res.status(401).json({ message: 'No refresh token' });

  const hashedToken = crypto.createHash('sha256').update(refreshToken).digest('hex');
  const user = await User.findOne({
    refreshToken: hashedToken,
    refreshTokenExpiry: { $gt: Date.now() }
  });

  if (!user) return res.status(401).json({ message: 'Invalid or expired refresh token' });

  // Rotate: issue new token pair (invalidates old)
  const { accessToken, refreshToken: newRefreshToken } = generateTokens(user._id);
  user.refreshToken       = crypto.createHash('sha256').update(newRefreshToken).digest('hex');
  user.refreshTokenExpiry = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000);
  await user.save();

  res.cookie('refreshToken', newRefreshToken, {
    httpOnly: true, secure: true, sameSite: 'strict', maxAge: 7 * 24 * 60 * 60 * 1000
  });
  res.json({ accessToken });
});

// ── Logout ────────────────────────────────────────────────
app.post('/api/auth/logout', protect, async (req, res) => {
  await User.findByIdAndUpdate(req.user.id, {
    $unset: { refreshToken: '', refreshTokenExpiry: '' }
  });
  res.clearCookie('refreshToken');
  res.json({ message: 'Logged out successfully' });
});
```

---

### Q14. How do you implement WebSockets with Socket.io in a MERN app?

```javascript
// ── SERVER: server.js ─────────────────────────────────────
const express   = require('express');
const { Server } = require('socket.io'); // npm install socket.io
const http      = require('http');
const jwt       = require('jsonwebtoken');

const app    = express();
const server = http.createServer(app);
const io     = new Server(server, {
  cors: { origin: 'http://localhost:3000', credentials: true }
});

// Socket auth middleware
io.use((socket, next) => {
  const token = socket.handshake.auth.token;
  try {
    socket.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    next(new Error('Authentication error'));
  }
});

// Track online users
const onlineUsers = new Map();

io.on('connection', (socket) => {
  const userId = socket.user.id;
  onlineUsers.set(userId, socket.id);
  io.emit('online-users', [...onlineUsers.keys()]);

  // Join personal room
  socket.join(`user:${userId}`);

  // Handle chat message
  socket.on('send-message', async ({ recipientId, content }) => {
    const message = await Message.create({ sender: userId, recipient: recipientId, content });
    const populated = await message.populate('sender', 'name avatar');

    // Send to recipient
    io.to(`user:${recipientId}`).emit('new-message', populated);
    // Echo back to sender
    socket.emit('new-message', populated);
  });

  // Typing indicator
  socket.on('typing', ({ recipientId }) => {
    io.to(`user:${recipientId}`).emit('user-typing', { userId });
  });

  socket.on('disconnect', () => {
    onlineUsers.delete(userId);
    io.emit('online-users', [...onlineUsers.keys()]);
  });
});

// ── CLIENT: useSocket.js ──────────────────────────────────
import { useEffect, useRef } from 'react';
import { io } from 'socket.io-client'; // npm install socket.io-client

export function useSocket(token) {
  const socketRef = useRef(null);

  useEffect(() => {
    socketRef.current = io('http://localhost:5000', {
      auth: { token },
      reconnectionAttempts: 5
    });

    socketRef.current.on('connect_error', (err) => {
      console.error('Socket error:', err.message);
    });

    return () => socketRef.current?.disconnect();
  }, [token]);

  return socketRef;
}
```

---

### Q15. How do you implement a robust caching layer with Redis?

```javascript
const redis = require('ioredis'); // npm install ioredis
const client = new redis(process.env.REDIS_URL);

// ── Cache middleware factory ───────────────────────────────
const cache = (keyFn, ttlSeconds = 300) => async (req, res, next) => {
  const key = typeof keyFn === 'function' ? keyFn(req) : keyFn;

  try {
    const cached = await client.get(key);
    if (cached) {
      res.setHeader('X-Cache', 'HIT');
      return res.json(JSON.parse(cached));
    }
  } catch (err) {
    console.error('Redis read error:', err);
  }

  // Intercept res.json to cache the response
  const originalJson = res.json.bind(res);
  res.json = async (data) => {
    try {
      await client.setex(key, ttlSeconds, JSON.stringify(data));
    } catch (err) {
      console.error('Redis write error:', err);
    }
    res.setHeader('X-Cache', 'MISS');
    return originalJson(data);
  };

  next();
};

// Cache invalidation
const invalidateCache = async (pattern) => {
  const keys = await client.keys(pattern);
  if (keys.length > 0) await client.del(...keys);
};

// Usage
app.get('/api/products',     cache(req => `products:${req.query.page || 1}`, 600), getProducts);
app.get('/api/products/:id', cache(req => `product:${req.params.id}`, 3600),       getProduct);

// Invalidate on mutation
app.post('/api/products', async (req, res) => {
  const product = await Product.create(req.body);
  await invalidateCache('products:*');
  res.status(201).json(product);
});

// ── Cache aside pattern for complex data ──────────────────
async function getUserWithPosts(userId) {
  const cacheKey = `user-posts:${userId}`;
  const cached = await client.get(cacheKey);
  if (cached) return JSON.parse(cached);

  const data = await User.findById(userId).populate('posts').lean();
  await client.setex(cacheKey, 1800, JSON.stringify(data));
  return data;
}
```

---

### Q16. How do you build a job queue with Bull for background tasks?

```javascript
const Bull   = require('bull');   // npm install bull
const nodemailer = require('nodemailer');

// ── Create queues ─────────────────────────────────────────
const emailQueue   = new Bull('email',   { redis: process.env.REDIS_URL });
const reportQueue  = new Bull('reports', { redis: process.env.REDIS_URL });

// ── Define processors ─────────────────────────────────────
emailQueue.process('welcome', async (job) => {
  const { to, name } = job.data;
  await transporter.sendMail({
    from: 'noreply@app.com',
    to,
    subject: 'Welcome!',
    html: `<h1>Welcome, ${name}!</h1>`
  });
  return { sent: true };
});

emailQueue.process('password-reset', 5, async (job) => { // 5 concurrent
  const { to, resetUrl } = job.data;
  await transporter.sendMail({ to, subject: 'Password Reset', html: `<a href="${resetUrl}">Reset</a>` });
});

reportQueue.process('generate-csv', async (job, done) => {
  const { reportId } = job.data;
  try {
    // Progress updates
    job.progress(10);
    const data = await fetchReportData(reportId);
    job.progress(50);
    const csv = await generateCSV(data);
    job.progress(80);
    await uploadToS3(`reports/${reportId}.csv`, csv);
    job.progress(100);
    done(null, { url: `https://s3.amazonaws.com/reports/${reportId}.csv` });
  } catch (err) {
    done(err);
  }
});

// ── Event listeners ───────────────────────────────────────
emailQueue.on('completed', (job, result) => console.log(`Email sent: job ${job.id}`));
emailQueue.on('failed',    (job, err)    => console.error(`Email failed: job ${job.id}`, err));

// ── Add jobs from routes ───────────────────────────────────
app.post('/api/auth/register', async (req, res) => {
  const user = await User.create(req.body);
  await emailQueue.add('welcome', { to: user.email, name: user.name }, {
    attempts: 3,
    backoff: { type: 'exponential', delay: 2000 }
  });
  res.status(201).json(user);
});
```

---

### Q17. How do you implement GraphQL with Express?

```javascript
// npm install @apollo/server graphql
const { ApolloServer, gql } = require('@apollo/server');
const { expressMiddleware }  = require('@apollo/server/express4');

// ── Schema definition ─────────────────────────────────────
const typeDefs = gql`
  type User {
    id:    ID!
    name:  String!
    email: String!
    posts: [Post!]!
  }

  type Post {
    id:      ID!
    title:   String!
    content: String!
    author:  User!
    likes:   Int!
  }

  type Query {
    users(page: Int, limit: Int): [User!]!
    user(id: ID!):                User
    posts(authorId: ID):          [Post!]!
  }

  type Mutation {
    createPost(title: String!, content: String!): Post!
    likePost(id: ID!):                            Post!
    deletePost(id: ID!):                          Boolean!
  }

  type Subscription {
    postLiked(postId: ID!): Post!
  }
`;

// ── Resolvers ─────────────────────────────────────────────
const resolvers = {
  Query: {
    users: async (_, { page = 1, limit = 10 }) =>
      User.find().skip((page - 1) * limit).limit(limit).lean(),
    user:  async (_, { id }) => User.findById(id).lean(),
    posts: async (_, { authorId }) =>
      Post.find(authorId ? { author: authorId } : {}).lean()
  },
  Mutation: {
    createPost: async (_, args, { user }) => {
      if (!user) throw new Error('Not authenticated');
      return Post.create({ ...args, author: user.id });
    },
    likePost: async (_, { id }) => {
      const post = await Post.findByIdAndUpdate(id, { $inc: { likes: 1 } }, { new: true });
      pubsub.publish('POST_LIKED', { postLiked: post, postId: id });
      return post;
    }
  },
  User: { posts: (parent) => Post.find({ author: parent._id }).lean() },
  Post: { author: (parent) => User.findById(parent.author).lean() }
};

// ── Server setup ──────────────────────────────────────────
const server = new ApolloServer({
  typeDefs, resolvers,
  formatError: (err) => ({ message: err.message, code: err.extensions?.code })
});

await server.start();
app.use('/graphql', expressMiddleware(server, {
  context: async ({ req }) => {
    const token = req.headers.authorization?.split(' ')[1];
    const user  = token ? jwt.verify(token, process.env.JWT_SECRET) : null;
    return { user };
  }
}));
```

---

### Q18. How do you implement API versioning in Express?

```javascript
// ── Strategy 1: URL versioning ────────────────────────────
const v1Router = express.Router();
const v2Router = express.Router();

// V1 routes
v1Router.get('/users', (req, res) => res.json({ version: 'v1', data: [] }));

// V2 routes (new fields, different structure)
v2Router.get('/users', async (req, res) => {
  const users = await User.find().select('name email avatar role createdAt');
  res.json({ version: 'v2', data: users, meta: { total: users.length } });
});

app.use('/api/v1', v1Router);
app.use('/api/v2', v2Router);

// ── Strategy 2: Header versioning ─────────────────────────
const versionRouter = (req, res, next) => {
  const version = req.headers['api-version'] || '1';
  req.apiVersion = parseInt(version);
  next();
};

app.use(versionRouter);

app.get('/api/users', (req, res) => {
  if (req.apiVersion >= 2) {
    return res.json({ data: [], pagination: {}, meta: {} });
  }
  return res.json([]);
});

// ── Strategy 3: Version controller factory ────────────────
const createVersionedHandler = (handlers) => (req, res, next) => {
  const version = `v${req.apiVersion || 1}`;
  const handler = handlers[version] || handlers['v1'];
  return handler(req, res, next);
};

app.get('/api/products', createVersionedHandler({
  v1: (req, res) => res.json({ products: [] }),
  v2: async (req, res) => {
    const products = await Product.find().populate('category');
    res.json({ products, total: products.length });
  }
}));
```

---

### Q19. How do you implement server-sent events (SSE) for real-time updates?

```javascript
// ── SERVER: SSE endpoint ──────────────────────────────────
const clients = new Map(); // userId → res

app.get('/api/events', protect, (req, res) => {
  res.setHeader('Content-Type',  'text/event-stream');
  res.setHeader('Cache-Control', 'no-cache');
  res.setHeader('Connection',    'keep-alive');
  res.setHeader('X-Accel-Buffering', 'no'); // Disable Nginx buffering
  res.flushHeaders();

  const userId = req.user.id;
  clients.set(userId, res);

  // Send initial ping
  res.write(`event: connected\ndata: ${JSON.stringify({ userId })}\n\n`);

  // Keep-alive ping every 30s
  const ping = setInterval(() => res.write(': ping\n\n'), 30000);

  req.on('close', () => {
    clearInterval(ping);
    clients.delete(userId);
    console.log(`SSE client disconnected: ${userId}`);
  });
});

// ── Event broadcaster ─────────────────────────────────────
function sendEvent(userId, event, data) {
  const client = clients.get(userId.toString());
  if (client) {
    client.write(`event: ${event}\n`);
    client.write(`data: ${JSON.stringify(data)}\n\n`);
  }
}

function broadcastEvent(event, data) {
  clients.forEach((res) => {
    res.write(`event: ${event}\ndata: ${JSON.stringify(data)}\n\n`);
  });
}

// Trigger events from anywhere
app.post('/api/orders', protect, async (req, res) => {
  const order = await Order.create({ ...req.body, userId: req.user.id });
  sendEvent(req.user.id, 'order-created', { orderId: order._id, total: order.total });
  broadcastEvent('new-order', { count: await Order.countDocuments() });
  res.status(201).json(order);
});

// ── CLIENT ────────────────────────────────────────────────
import { useEffect } from 'react';

function useSSE(token) {
  useEffect(() => {
    const es = new EventSource(`/api/events`, {
      withCredentials: true
    });

    es.addEventListener('order-created', (e) => {
      const data = JSON.parse(e.data);
      console.log('New order:', data.orderId);
    });

    es.onerror = () => es.close();
    return () => es.close();
  }, [token]);
}
```

---

### Q20. How do you write integration tests with Supertest?

```javascript
// npm install --save-dev supertest jest @types/supertest
const request = require('supertest');
const mongoose = require('mongoose');
const app      = require('../app'); // Express app (without listen)

describe('User API Integration Tests', () => {
  let authToken;
  let createdUserId;

  beforeAll(async () => {
    await mongoose.connect(process.env.MONGO_TEST_URI);
  });

  afterAll(async () => {
    await User.deleteMany({});
    await mongoose.connection.close();
  });

  describe('POST /api/auth/register', () => {
    it('should register a new user', async () => {
      const res = await request(app)
        .post('/api/auth/register')
        .send({ name: 'Test User', email: 'test@example.com', password: 'Password123!' });

      expect(res.statusCode).toBe(201);
      expect(res.body).toHaveProperty('token');
      expect(res.body.user).toMatchObject({ name: 'Test User', email: 'test@example.com' });
      expect(res.body.user.password).toBeUndefined(); // Never expose password

      authToken = res.body.token;
      createdUserId = res.body.user._id;
    });

    it('should reject duplicate email', async () => {
      const res = await request(app)
        .post('/api/auth/register')
        .send({ name: 'Another', email: 'test@example.com', password: 'Password123!' });

      expect(res.statusCode).toBe(409);
      expect(res.body.message).toMatch(/already exists/i);
    });
  });

  describe('GET /api/users (protected)', () => {
    it('should reject unauthenticated requests', async () => {
      const res = await request(app).get('/api/users');
      expect(res.statusCode).toBe(401);
    });

    it('should return users when authenticated', async () => {
      const res = await request(app)
        .get('/api/users')
        .set('Authorization', `Bearer ${authToken}`);

      expect(res.statusCode).toBe(200);
      expect(Array.isArray(res.body)).toBe(true);
    });
  });
});
```

---

## ⚛️ Advanced React.js

### Q21. How do you implement code splitting and dynamic imports?

```jsx
import { lazy, Suspense, startTransition, useState } from 'react';

// Lazy load route components
const Dashboard = lazy(() => import('./pages/Dashboard'));
const Analytics = lazy(() => import('./pages/Analytics'));

// Lazy with named export
const HeavyChart = lazy(() =>
  import('./components/HeavyChart').then(module => ({ default: module.HeavyChart }))
);

// Loading fallback component
function PageLoader() {
  return (
    <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}>
      <div className="spinner" />
    </div>
  );
}

// Use startTransition for non-urgent navigation
function App() {
  const [page, setPage] = useState('home');

  const navigate = (newPage) => {
    startTransition(() => setPage(newPage));
  };

  return (
    <Suspense fallback={<PageLoader />}>
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/analytics" element={
          <Suspense fallback={<p>Loading chart...</p>}>
            <HeavyChart />
          </Suspense>
        } />
      </Routes>
    </Suspense>
  );
}

// Preload on hover for instant navigation
const preloadDashboard = () => import('./pages/Dashboard');
<Link to="/dashboard" onMouseEnter={preloadDashboard}>Dashboard</Link>
```

---

### Q22. How do you implement advanced data fetching patterns with React Query?

```jsx
// npm install @tanstack/react-query
import { useQuery, useMutation, useInfiniteQuery, useQueryClient } from '@tanstack/react-query';
import api from '../api/axiosConfig';

// ── Query client setup ────────────────────────────────────
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime:   5 * 60 * 1000, // 5 minutes
      gcTime:     10 * 60 * 1000, // 10 minutes (formerly cacheTime)
      retry:       2,
      refetchOnWindowFocus: false
    }
  }
});

// ── Query hooks ───────────────────────────────────────────
function useUsers(filters) {
  return useQuery({
    queryKey: ['users', filters],
    queryFn:  () => api.get('/users', { params: filters }).then(r => r.data),
    placeholderData: (previousData) => previousData, // Keep old data while loading
    select: (data) => data.sort((a, b) => a.name.localeCompare(b.name))
  });
}

// ── Infinite scroll query ─────────────────────────────────
function useInfinitePosts() {
  return useInfiniteQuery({
    queryKey: ['posts'],
    queryFn:  ({ pageParam = null }) =>
      api.get('/posts', { params: { cursor: pageParam, limit: 20 } }).then(r => r.data),
    getNextPageParam: (lastPage) => lastPage.nextCursor ?? undefined,
  });
}

// ── Mutation with optimistic update ──────────────────────
function useUpdateUser() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }) => api.put(`/users/${id}`, data).then(r => r.data),
    onMutate: async ({ id, data }) => {
      await qc.cancelQueries({ queryKey: ['users'] });
      const previous = qc.getQueryData(['users']);
      qc.setQueryData(['users'], old =>
        old?.map(u => u._id === id ? { ...u, ...data } : u)
      );
      return { previous }; // Snapshot for rollback
    },
    onError: (err, _, context) => {
      qc.setQueryData(['users'], context?.previous); // Rollback
    },
    onSettled: () => {
      qc.invalidateQueries({ queryKey: ['users'] }); // Refetch
    }
  });
}
```

---

### Q23. How do you build a performant virtualized list in React?

```jsx
// npm install @tanstack/react-virtual
import { useVirtualizer } from '@tanstack/react-virtual';
import { useRef, useCallback } from 'react';

function VirtualizedList({ items, onLoadMore, hasNextPage, isFetching }) {
  const parentRef = useRef(null);

  const virtualizer = useVirtualizer({
    count:          hasNextPage ? items.length + 1 : items.length,
    getScrollElement: () => parentRef.current,
    estimateSize:   () => 80, // Estimated row height in px
    overscan:       5,         // Render 5 extra items beyond viewport
  });

  const virtualItems = virtualizer.getVirtualItems();

  // Load more when reaching the end
  const lastItem = virtualItems[virtualItems.length - 1];
  if (lastItem && lastItem.index >= items.length - 1 && hasNextPage && !isFetching) {
    onLoadMore();
  }

  return (
    <div
      ref={parentRef}
      style={{ height: '600px', overflow: 'auto' }}
    >
      {/* Total scrollable height */}
      <div style={{ height: `${virtualizer.getTotalSize()}px`, position: 'relative' }}>
        {virtualItems.map((virtualRow) => {
          const item = items[virtualRow.index];
          return (
            <div
              key={virtualRow.index}
              ref={virtualizer.measureElement}
              data-index={virtualRow.index}
              style={{
                position:  'absolute',
                top:       0,
                transform: `translateY(${virtualRow.start}px)`,
                width:     '100%',
              }}
            >
              {item
                ? <UserRow user={item} />
                : isFetching ? <Skeleton /> : null
              }
            </div>
          );
        })}
      </div>
    </div>
  );
}
```

---

### Q24. How do you implement advanced React patterns — Compound, Render Props, HOC?

```jsx
// ── Compound Component Pattern ────────────────────────────
const TabContext = React.createContext();

function Tabs({ children, defaultTab }) {
  const [activeTab, setActiveTab] = useState(defaultTab);
  return (
    <TabContext.Provider value={{ activeTab, setActiveTab }}>
      <div className="tabs">{children}</div>
    </TabContext.Provider>
  );
}
Tabs.List = function TabList({ children }) {
  return <div className="tab-list">{children}</div>;
};
Tabs.Tab = function Tab({ id, children }) {
  const { activeTab, setActiveTab } = useContext(TabContext);
  return (
    <button
      className={activeTab === id ? 'active' : ''}
      onClick={() => setActiveTab(id)}
    >{children}</button>
  );
};
Tabs.Panel = function TabPanel({ id, children }) {
  const { activeTab } = useContext(TabContext);
  return activeTab === id ? <div className="tab-panel">{children}</div> : null;
};

// Usage
<Tabs defaultTab="profile">
  <Tabs.List>
    <Tabs.Tab id="profile">Profile</Tabs.Tab>
    <Tabs.Tab id="settings">Settings</Tabs.Tab>
  </Tabs.List>
  <Tabs.Panel id="profile"><ProfileForm /></Tabs.Panel>
  <Tabs.Panel id="settings"><SettingsForm /></Tabs.Panel>
</Tabs>

// ── Higher-Order Component (HOC) ──────────────────────────
function withAuth(WrappedComponent, requiredRole) {
  return function AuthGuard(props) {
    const { user } = useAuth();
    if (!user) return <Navigate to="/login" />;
    if (requiredRole && user.role !== requiredRole) return <Forbidden />;
    return <WrappedComponent {...props} user={user} />;
  };
}
const AdminDashboard = withAuth(Dashboard, 'admin');

// ── Render Props ──────────────────────────────────────────
function DataFetcher({ url, render }) {
  const { data, loading, error } = useFetch(url);
  return render({ data, loading, error });
}

<DataFetcher
  url="/api/users"
  render={({ data, loading }) =>
    loading ? <Spinner /> : <UserTable users={data} />
  }
/>
```

---

### Q25. How do you implement a global error boundary in React?

```jsx
import { Component } from 'react';

// Class component — only way to catch render errors
class ErrorBoundary extends Component {
  state = { hasError: false, error: null, errorInfo: null };

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    this.setState({ errorInfo });
    // Send to error tracking service
    if (process.env.NODE_ENV === 'production') {
      logErrorToSentry(error, errorInfo);
    }
  }

  handleReset = () => {
    this.setState({ hasError: false, error: null, errorInfo: null });
  };

  render() {
    if (this.state.hasError) {
      return this.props.fallback ? (
        this.props.fallback(this.state.error, this.handleReset)
      ) : (
        <div className="error-page">
          <h2>Something went wrong.</h2>
          <button onClick={this.handleReset}>Try Again</button>
        </div>
      );
    }
    return this.props.children;
  }
}

// Usage with custom fallback
function App() {
  return (
    <ErrorBoundary
      fallback={(error, reset) => (
        <div>
          <h2>Error: {error?.message}</h2>
          <button onClick={reset}>Reload</button>
        </div>
      )}
    >
      <Router>
        {/* Wrap individual routes for isolated error handling */}
        <ErrorBoundary>
          <Dashboard />
        </ErrorBoundary>
      </Router>
    </ErrorBoundary>
  );
}
```

---

### Q26. How do you implement micro-frontends with React?

```jsx
// ── Module Federation (Webpack 5) ─────────────────────────
// Shell app — webpack.config.js
new ModuleFederationPlugin({
  name: 'shell',
  remotes: {
    authApp:    'authApp@http://localhost:3001/remoteEntry.js',
    dashApp:    'dashApp@http://localhost:3002/remoteEntry.js',
  },
  shared: { react: { singleton: true }, 'react-dom': { singleton: true } }
});

// Auth micro-frontend — webpack.config.js
new ModuleFederationPlugin({
  name:    'authApp',
  filename:'remoteEntry.js',
  exposes: { './LoginPage': './src/pages/LoginPage', './AuthProvider': './src/context/AuthProvider' },
  shared:  { react: { singleton: true } }
});

// Shell app — dynamic import of remote component
const LoginPage   = lazy(() => import('authApp/LoginPage'));
const AuthProvider = lazy(() => import('authApp/AuthProvider'));

function App() {
  return (
    <Suspense fallback={<div>Loading module...</div>}>
      <AuthProvider>
        <Routes>
          <Route path="/login" element={<LoginPage />} />
        </Routes>
      </AuthProvider>
    </Suspense>
  );
}

// ── Communication between micro-frontends ─────────────────
// Using a shared event bus
const EventBus = {
  events: {},
  on:   (e, fn) => { (EventBus.events[e] = EventBus.events[e] || []).push(fn); },
  off:  (e, fn) => { EventBus.events[e] = EventBus.events[e]?.filter(f => f !== fn); },
  emit: (e, data) => { EventBus.events[e]?.forEach(fn => fn(data)); }
};

window.__APP_EVENT_BUS__ = EventBus;
```

---

### Q27. How do you implement advanced form management with React Hook Form and Zod?

```jsx
// npm install react-hook-form zod @hookform/resolvers
import { useForm, useFieldArray, Controller } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';

// ── Zod schema ────────────────────────────────────────────
const orderSchema = z.object({
  customer: z.object({
    name:  z.string().min(2, 'Name too short'),
    email: z.string().email('Invalid email'),
    phone: z.string().regex(/^\+?[\d\s-]{10,}$/, 'Invalid phone')
  }),
  items: z.array(z.object({
    productId: z.string().min(1, 'Select a product'),
    quantity:  z.number().min(1).max(100),
    price:     z.number().positive()
  })).min(1, 'At least one item required'),
  discount: z.number().min(0).max(100).optional(),
  notes:    z.string().max(500).optional()
});

type OrderForm = z.infer<typeof orderSchema>;

function OrderForm() {
  const { register, control, handleSubmit, watch, formState: { errors, isSubmitting } } = useForm({
    resolver: zodResolver(orderSchema),
    defaultValues: { items: [{ productId: '', quantity: 1, price: 0 }] }
  });

  // Dynamic field array
  const { fields, append, remove } = useFieldArray({ control, name: 'items' });

  const items    = watch('items');
  const discount = watch('discount') || 0;
  const subtotal = items.reduce((sum, i) => sum + (i.price * i.quantity), 0);
  const total    = subtotal * (1 - discount / 100);

  const onSubmit = async (data) => {
    await api.post('/orders', data);
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register('customer.name')} placeholder="Name" />
      {errors.customer?.name && <span>{errors.customer.name.message}</span>}

      {fields.map((field, index) => (
        <div key={field.id}>
          <input {...register(`items.${index}.quantity`, { valueAsNumber: true })} type="number" />
          {errors.items?.[index]?.quantity && <span>{errors.items[index].quantity.message}</span>}
          <button type="button" onClick={() => remove(index)}>Remove</button>
        </div>
      ))}

      <button type="button" onClick={() => append({ productId: '', quantity: 1, price: 0 })}>
        Add Item
      </button>

      <p>Total: ${total.toFixed(2)}</p>
      <button type="submit" disabled={isSubmitting}>
        {isSubmitting ? 'Submitting...' : 'Place Order'}
      </button>
    </form>
  );
}
```

---

### Q28. How do you implement advanced animations with Framer Motion?

```jsx
// npm install framer-motion
import { motion, AnimatePresence, useScroll, useTransform, useSpring } from 'framer-motion';

// ── Page transitions ──────────────────────────────────────
const pageVariants = {
  initial:  { opacity: 0, x: '-100vw' },
  animate:  { opacity: 1, x: 0, transition: { type: 'spring', stiffness: 120 } },
  exit:     { opacity: 0, x: '100vw', transition: { duration: 0.2 } }
};

function PageWrapper({ children }) {
  return (
    <motion.div variants={pageVariants} initial="initial" animate="animate" exit="exit">
      {children}
    </motion.div>
  );
}

// ── Staggered list animation ──────────────────────────────
const container = {
  hidden: {},
  show:   { transition: { staggerChildren: 0.1 } }
};

const item = {
  hidden: { opacity: 0, y: 20 },
  show:   { opacity: 1, y: 0 }
};

function AnimatedList({ items }) {
  return (
    <motion.ul variants={container} initial="hidden" animate="show">
      {items.map((item_) => (
        <motion.li key={item_._id} variants={item} layout>
          {item_.name}
        </motion.li>
      ))}
    </motion.ul>
  );
}

// ── Scroll-based parallax ─────────────────────────────────
function HeroSection() {
  const { scrollY } = useScroll();
  const y = useTransform(scrollY, [0, 500], [0, -150]);
  const opacity = useTransform(scrollY, [0, 300], [1, 0]);

  return (
    <div style={{ height: '100vh', overflow: 'hidden' }}>
      <motion.div style={{ y, opacity }}>
        <h1>Parallax Hero</h1>
      </motion.div>
    </div>
  );
}
```

---

### Q29. How do you implement PWA features in a React app?

```javascript
// ── Service Worker registration ───────────────────────────
// src/serviceWorkerRegistration.js
export function register() {
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
      navigator.serviceWorker
        .register('/sw.js')
        .then(reg => {
          // Check for updates
          reg.onupdatefound = () => {
            const worker = reg.installing;
            worker.onstatechange = () => {
              if (worker.state === 'installed' && navigator.serviceWorker.controller) {
                // New version available — notify user
                showUpdateBanner();
              }
            };
          };
        });
    });
  }
}

// ── public/sw.js (Service Worker) ────────────────────────
const CACHE_NAME = 'app-v1';
const STATIC_ASSETS = ['/', '/index.html', '/static/js/main.js', '/static/css/main.css'];

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(STATIC_ASSETS))
  );
});

// Cache-first for static, network-first for API
self.addEventListener('fetch', (e) => {
  const isAPI = e.request.url.includes('/api/');
  e.respondWith(
    isAPI
      ? fetch(e.request)
          .then(res => { caches.open(CACHE_NAME).then(c => c.put(e.request, res.clone())); return res; })
          .catch(() => caches.match(e.request))
      : caches.match(e.request).then(cached => cached || fetch(e.request))
  );
});

// ── Push notifications ────────────────────────────────────
async function subscribeToPush() {
  const reg = await navigator.serviceWorker.ready;
  const sub = await reg.pushManager.subscribe({
    userVisibleOnly:    true,
    applicationServerKey: urlBase64ToUint8Array(process.env.REACT_APP_VAPID_PUBLIC_KEY)
  });
  await api.post('/notifications/subscribe', sub);
}
```

---

### Q30. How do you implement accessibility (a11y) best practices in React?

```jsx
import { useRef, useId, useState } from 'react';

// ── Focus management ──────────────────────────────────────
function Modal({ isOpen, onClose, title, children }) {
  const closeRef = useRef(null);
  const id       = useId();

  // Focus trap on open
  useEffect(() => {
    if (isOpen) {
      closeRef.current?.focus();
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = '';
    }
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby={`${id}-title`}
      aria-describedby={`${id}-desc`}
    >
      <h2 id={`${id}-title`}>{title}</h2>
      <div id={`${id}-desc`}>{children}</div>
      <button ref={closeRef} onClick={onClose} aria-label="Close dialog">×</button>
    </div>
  );
}

// ── Accessible form ───────────────────────────────────────
function AccessibleForm() {
  const [error, setError] = useState('');
  const errorId = useId();

  return (
    <form noValidate>
      <label htmlFor="email">
        Email <span aria-hidden="true">*</span>
        <span className="sr-only">(required)</span>
      </label>
      <input
        id="email"
        type="email"
        required
        aria-required="true"
        aria-invalid={!!error}
        aria-describedby={error ? errorId : undefined}
      />
      {error && (
        <p id={errorId} role="alert" aria-live="polite">
          {error}
        </p>
      )}

      {/* Live region for async status */}
      <div aria-live="polite" aria-atomic="true" className="sr-only">
        {/* Screen reader announcements */}
      </div>
    </form>
  );
}
```

---

### Q31. How do you implement server-side rendering (SSR) with Next.js patterns?

```jsx
// ── Static Generation (SSG) ───────────────────────────────
// pages/blog/[slug].jsx (Next.js Pages Router)
export async function getStaticPaths() {
  const posts = await Post.find().select('slug').lean();
  return {
    paths:    posts.map(p => ({ params: { slug: p.slug } })),
    fallback: 'blocking' // ISR: generate new paths on demand
  };
}

export async function getStaticProps({ params }) {
  const post = await Post.findOne({ slug: params.slug }).populate('author').lean();
  if (!post) return { notFound: true };
  return {
    props:      { post: JSON.parse(JSON.stringify(post)) },
    revalidate: 60 // ISR: re-generate every 60 seconds
  };
}

// ── Server-Side Rendering (SSR) ───────────────────────────
export async function getServerSideProps({ req, params }) {
  const token = req.cookies.token;
  if (!token) return { redirect: { destination: '/login', permanent: false } };

  const user = jwt.verify(token, process.env.JWT_SECRET);
  const data = await fetchUserDashboard(user.id);

  return { props: { data: JSON.parse(JSON.stringify(data)) } };
}

// ── App Router (Next.js 13+) ──────────────────────────────
// app/products/page.jsx
async function ProductsPage({ searchParams }) {
  // This runs on the server
  const products = await Product.find({
    category: searchParams.category
  }).lean();

  return (
    <div>
      {/* Client component for interactivity */}
      <ProductFilters />
      {/* Server component for data display */}
      <ProductGrid products={products} />
    </div>
  );
}
```

---

### Q32. How do you implement optimistic UI updates?

```jsx
import { useState, useTransition } from 'react';
import { useOptimistic } from 'react'; // React 19+

function LikeButton({ post }) {
  const [optimisticPost, addOptimisticLike] = useOptimistic(
    post,
    (state, liked) => ({ ...state, likes: state.likes + (liked ? 1 : -1), likedByMe: liked })
  );

  const handleLike = async () => {
    const liked = !optimisticPost.likedByMe;
    addOptimisticLike(liked); // Instant UI update

    try {
      await api.post(`/posts/${post._id}/like`); // Actual API call
    } catch {
      addOptimisticLike(!liked); // Rollback on failure
    }
  };

  return (
    <button onClick={handleLike}>
      {optimisticPost.likedByMe ? '❤️' : '🤍'} {optimisticPost.likes}
    </button>
  );
}

// ── Without React 19 — manual optimistic update ───────────
function TodoList({ initialTodos }) {
  const [todos, setTodos] = useState(initialTodos);

  const toggleTodo = async (id) => {
    // Optimistically update
    const previousTodos = todos;
    setTodos(prev => prev.map(t => t._id === id ? { ...t, done: !t.done } : t));

    try {
      await api.patch(`/todos/${id}/toggle`);
    } catch {
      setTodos(previousTodos); // Rollback
      toast.error('Failed to update todo');
    }
  };

  return (
    <ul>
      {todos.map(todo => (
        <li key={todo._id} onClick={() => toggleTodo(todo._id)}
            style={{ textDecoration: todo.done ? 'line-through' : 'none' }}>
          {todo.title}
        </li>
      ))}
    </ul>
  );
}
```

---

### Q33. How do you handle state machines with XState in React?

```jsx
// npm install xstate @xstate/react
import { createMachine, assign } from 'xstate';
import { useMachine } from '@xstate/react';

const authMachine = createMachine({
  id: 'auth',
  initial: 'idle',
  context: { user: null, error: null },
  states: {
    idle: {
      on: { LOGIN: 'loading' }
    },
    loading: {
      invoke: {
        src: (ctx, event) => api.post('/auth/login', event.credentials),
        onDone: {
          target: 'authenticated',
          actions: assign({ user: (_, event) => event.data, error: null })
        },
        onError: {
          target: 'error',
          actions: assign({ error: (_, event) => event.data.message })
        }
      }
    },
    authenticated: {
      on: { LOGOUT: { target: 'idle', actions: assign({ user: null }) } }
    },
    error: {
      on: { RETRY: 'loading', RESET: 'idle' }
    }
  }
});

function LoginForm() {
  const [state, send] = useMachine(authMachine);

  const handleSubmit = (e) => {
    e.preventDefault();
    send({ type: 'LOGIN', credentials: { email, password } });
  };

  return (
    <form onSubmit={handleSubmit}>
      {state.matches('error')         && <Alert>{state.context.error}</Alert>}
      {state.matches('authenticated') && <Redirect to="/dashboard" />}
      <button type="submit" disabled={state.matches('loading')}>
        {state.matches('loading') ? 'Logging in...' : 'Login'}
      </button>
    </form>
  );
}
```

---

### Q34. How do you implement drag-and-drop with dnd-kit?

```jsx
// npm install @dnd-kit/core @dnd-kit/sortable @dnd-kit/utilities
import {
  DndContext, closestCenter, KeyboardSensor, PointerSensor, useSensor, useSensors
} from '@dnd-kit/core';
import {
  arrayMove, SortableContext, sortableKeyboardCoordinates,
  verticalListSortingStrategy, useSortable
} from '@dnd-kit/sortable';
import { CSS } from '@dnd-kit/utilities';

// ── Sortable item ─────────────────────────────────────────
function SortableItem({ id, task }) {
  const { attributes, listeners, setNodeRef, transform, transition, isDragging } = useSortable({ id });
  const style = {
    transform:  CSS.Transform.toString(transform),
    transition,
    opacity:    isDragging ? 0.5 : 1,
    cursor:     'grab'
  };

  return (
    <div ref={setNodeRef} style={style} {...attributes} {...listeners}>
      {task.title}
    </div>
  );
}

// ── Kanban board ──────────────────────────────────────────
function KanbanBoard() {
  const [tasks, setTasks] = useState(initialTasks);

  const sensors = useSensors(
    useSensor(PointerSensor),
    useSensor(KeyboardSensor, { coordinateGetter: sortableKeyboardCoordinates })
  );

  const handleDragEnd = async ({ active, over }) => {
    if (!over || active.id === over.id) return;

    const oldIndex = tasks.findIndex(t => t._id === active.id);
    const newIndex = tasks.findIndex(t => t._id === over.id);
    const newOrder = arrayMove(tasks, oldIndex, newIndex);

    setTasks(newOrder); // Optimistic update
    await api.patch('/tasks/reorder', { order: newOrder.map(t => t._id) });
  };

  return (
    <DndContext sensors={sensors} collisionDetection={closestCenter} onDragEnd={handleDragEnd}>
      <SortableContext items={tasks.map(t => t._id)} strategy={verticalListSortingStrategy}>
        {tasks.map(task => (
          <SortableItem key={task._id} id={task._id} task={task} />
        ))}
      </SortableContext>
    </DndContext>
  );
}
```

---

### Q35. How do you implement internationalization (i18n) in React?

```jsx
// npm install react-i18next i18next i18next-browser-languagedetector
import i18n from 'i18next';
import { initReactI18next, useTranslation, Trans } from 'react-i18next';

// ── Setup ─────────────────────────────────────────────────
i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources: {
      en: { translation: {
        'nav.home':        'Home',
        'greeting':        'Hello, {{name}}!',
        'items_count':     '{{count}} item',
        'items_count_other':'{{count}} items',
        'welcome_message': 'Welcome to <strong>{{appName}}</strong>'
      }},
      hi: { translation: {
        'nav.home':        'होम',
        'greeting':        'नमस्ते, {{name}}!',
        'items_count':     '{{count}} आइटम',
      }}
    },
    lng:            'en',
    fallbackLng:    'en',
    interpolation:  { escapeValue: false }
  });

// ── Usage in components ───────────────────────────────────
function App() {
  const { t, i18n } = useTranslation();

  return (
    <div>
      {/* Basic translation */}
      <nav>{t('nav.home')}</nav>

      {/* With interpolation */}
      <h1>{t('greeting', { name: 'Alice' })}</h1>

      {/* Pluralization */}
      <p>{t('items_count', { count: 5 })}</p>

      {/* Rich text with Trans component */}
      <Trans i18nKey="welcome_message" values={{ appName: 'MyApp' }}
        components={{ strong: <strong /> }}
      />

      {/* Language switcher */}
      <select value={i18n.language} onChange={e => i18n.changeLanguage(e.target.value)}>
        <option value="en">English</option>
        <option value="hi">हिंदी</option>
      </select>
    </div>
  );
}
```

---

## 🟢 Advanced Node.js

### Q36. How do you implement clustering and worker threads?

```javascript
// ── Clustering — use all CPU cores ───────────────────────
const cluster = require('cluster');
const os      = require('os');
const express = require('express');

if (cluster.isPrimary) {
  const numCPUs = os.cpus().length;
  console.log(`Master process ${process.pid} running`);
  console.log(`Forking ${numCPUs} workers...`);

  for (let i = 0; i < numCPUs; i++) {
    cluster.fork();
  }

  // Respawn dead workers
  cluster.on('exit', (worker, code, signal) => {
    console.log(`Worker ${worker.process.pid} died (${signal || code}). Respawning...`);
    cluster.fork();
  });

  // Graceful restart: kill workers one at a time
  process.on('SIGUSR2', () => {
    const workers = Object.values(cluster.workers);
    const restartWorker = (i) => {
      if (i >= workers.length) return;
      workers[i].once('exit', () => {
        cluster.fork().once('listening', () => restartWorker(i + 1));
      });
      workers[i].kill();
    };
    restartWorker(0);
  });

} else {
  const app = require('./app');
  app.listen(3000, () => console.log(`Worker ${process.pid} started`));
}

// ── Worker Threads — CPU-intensive tasks ──────────────────
const { Worker, isMainThread, parentPort, workerData } = require('worker_threads');

// worker.js
if (!isMainThread) {
  const { data } = workerData;
  const result = data.reduce((sum, n) => sum + n, 0); // CPU heavy work
  parentPort.postMessage({ result });
}

// main.js
function runWorker(data) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(__filename, { workerData: { data } });
    worker.on('message', resolve);
    worker.on('error',   reject);
    worker.on('exit', (code) => {
      if (code !== 0) reject(new Error(`Worker stopped with exit code ${code}`));
    });
  });
}

app.post('/api/compute', async (req, res) => {
  const result = await runWorker(req.body.numbers); // Offload to worker
  res.json(result);
});
```

---

### Q37. How do you implement a microservices architecture with Node.js?

```javascript
// ── Service discovery with message broker (RabbitMQ) ─────
const amqp = require('amqplib'); // npm install amqplib

// ── Message Publisher (Order Service) ────────────────────
async function publishEvent(exchange, routingKey, data) {
  const conn    = await amqp.connect(process.env.RABBITMQ_URL);
  const channel = await conn.createChannel();

  await channel.assertExchange(exchange, 'topic', { durable: true });
  channel.publish(exchange, routingKey, Buffer.from(JSON.stringify(data)), { persistent: true });

  console.log(`Published: ${routingKey}`, data);
  setTimeout(() => conn.close(), 500);
}

// Order created → publish event
app.post('/api/orders', async (req, res) => {
  const order = await Order.create(req.body);
  await publishEvent('orders', 'order.created', {
    orderId:    order._id,
    userId:     order.userId,
    items:      order.items,
    total:      order.total
  });
  res.status(201).json(order);
});

// ── Message Consumer (Notification Service) ──────────────
async function consumeEvents() {
  const conn    = await amqp.connect(process.env.RABBITMQ_URL);
  const channel = await conn.createChannel();

  await channel.assertExchange('orders', 'topic', { durable: true });
  const { queue } = await channel.assertQueue('notification-service', { durable: true });

  await channel.bindQueue(queue, 'orders', 'order.*');
  channel.prefetch(10); // Process 10 messages concurrently

  channel.consume(queue, async (msg) => {
    if (!msg) return;
    const event = JSON.parse(msg.content.toString());

    try {
      if (msg.fields.routingKey === 'order.created') {
        await sendOrderConfirmation(event.userId, event.orderId);
      }
      channel.ack(msg);
    } catch (err) {
      channel.nack(msg, false, true); // Requeue on failure
    }
  });
}
```

---

### Q38. How do you implement comprehensive logging with Winston?

```javascript
const winston    = require('winston');         // npm install winston
const DailyRotateFile = require('winston-daily-rotate-file'); // npm install winston-daily-rotate-file

// ── Logger configuration ──────────────────────────────────
const logger = winston.createLogger({
  level:  process.env.LOG_LEVEL || 'info',
  format: winston.format.combine(
    winston.format.timestamp(),
    winston.format.errors({ stack: true }),
    winston.format.json()
  ),
  defaultMeta: { service: 'api-server', version: process.env.npm_package_version },
  transports: [
    // Console (development)
    new winston.transports.Console({
      format: winston.format.combine(
        winston.format.colorize(),
        winston.format.printf(({ level, message, timestamp, ...meta }) =>
          `${timestamp} [${level}]: ${message} ${Object.keys(meta).length ? JSON.stringify(meta) : ''}`
        )
      )
    }),
    // Daily rotating files (production)
    new DailyRotateFile({
      filename:     'logs/error-%DATE%.log',
      datePattern:  'YYYY-MM-DD',
      level:        'error',
      maxSize:      '20m',
      maxFiles:     '30d',
      zippedArchive: true
    }),
    new DailyRotateFile({
      filename:    'logs/combined-%DATE%.log',
      datePattern: 'YYYY-MM-DD',
      maxFiles:    '14d'
    })
  ]
});

// ── Request logger middleware ─────────────────────────────
const requestLogger = (req, res, next) => {
  const start = Date.now();
  res.on('finish', () => {
    const duration = Date.now() - start;
    const level = res.statusCode >= 500 ? 'error'
                : res.statusCode >= 400 ? 'warn'
                : 'info';
    logger[level]('HTTP Request', {
      method:   req.method,
      url:      req.originalUrl,
      status:   res.statusCode,
      duration: `${duration}ms`,
      ip:       req.ip,
      userId:   req.user?.id
    });
  });
  next();
};

app.use(requestLogger);
module.exports = logger;
```

---

### Q39. How do you implement graceful shutdown and health checks?

```javascript
const http = require('http');

const server = http.createServer(app);
let isShuttingDown = false;

// ── Health check endpoint ─────────────────────────────────
app.get('/health', async (req, res) => {
  const checks = {
    status:    'ok',
    timestamp: new Date().toISOString(),
    uptime:    process.uptime(),
    memory:    process.memoryUsage(),
    checks: {
      database: 'unknown',
      redis:    'unknown'
    }
  };

  // Check MongoDB
  try {
    await mongoose.connection.db.admin().ping();
    checks.checks.database = 'healthy';
  } catch {
    checks.checks.database = 'unhealthy';
    checks.status = 'degraded';
  }

  // Check Redis
  try {
    await redisClient.ping();
    checks.checks.redis = 'healthy';
  } catch {
    checks.checks.redis = 'unhealthy';
    checks.status = 'degraded';
  }

  const statusCode = checks.status === 'ok' ? 200 : 503;
  res.status(statusCode).json(checks);
});

// Readiness probe
app.get('/ready', (req, res) => {
  if (isShuttingDown) return res.status(503).json({ ready: false });
  res.json({ ready: true });
});

// ── Graceful shutdown ─────────────────────────────────────
async function gracefulShutdown(signal) {
  console.log(`Received ${signal}. Starting graceful shutdown...`);
  isShuttingDown = true;

  // Stop accepting new requests
  server.close(async () => {
    console.log('HTTP server closed');

    // Close database connections
    await mongoose.connection.close();
    console.log('MongoDB connection closed');

    // Close Redis
    await redisClient.quit();
    console.log('Redis connection closed');

    // Drain job queues
    await emailQueue.close();
    console.log('Job queues drained');

    process.exit(0);
  });

  // Force shutdown after 30s
  setTimeout(() => {
    console.error('Forced shutdown after timeout');
    process.exit(1);
  }, 30000);
}

process.on('SIGTERM', () => gracefulShutdown('SIGTERM'));
process.on('SIGINT',  () => gracefulShutdown('SIGINT'));

// Handle uncaught errors (don't silently die)
process.on('uncaughtException',  (err) => { logger.error('Uncaught Exception', err); gracefulShutdown('uncaughtException'); });
process.on('unhandledRejection', (err) => { logger.error('Unhandled Rejection', err); });
```

---

### Q40. How do you implement OpenTelemetry observability?

```javascript
// npm install @opentelemetry/sdk-node @opentelemetry/auto-instrumentations-node
// tracing.js — must be loaded FIRST
const { NodeSDK }         = require('@opentelemetry/sdk-node');
const { getNodeAutoInstrumentations } = require('@opentelemetry/auto-instrumentations-node');
const { OTLPTraceExporter }           = require('@opentelemetry/exporter-trace-otlp-http');
const { Resource }        = require('@opentelemetry/resources');
const { SEMRESATTRS_SERVICE_NAME } = require('@opentelemetry/semantic-conventions');

const sdk = new NodeSDK({
  resource: new Resource({ [SEMRESATTRS_SERVICE_NAME]: 'mern-api' }),
  traceExporter: new OTLPTraceExporter({ url: 'http://localhost:4318/v1/traces' }),
  instrumentations: [getNodeAutoInstrumentations({
    '@opentelemetry/instrumentation-express': { enabled: true },
    '@opentelemetry/instrumentation-mongoose': { enabled: true },
    '@opentelemetry/instrumentation-http':    { enabled: true }
  })]
});

sdk.start();
process.on('SIGTERM', () => sdk.shutdown());

// ── Custom spans ──────────────────────────────────────────
const { trace, context, SpanStatusCode } = require('@opentelemetry/api');
const tracer = trace.getTracer('mern-api');

async function processOrder(orderId) {
  return tracer.startActiveSpan('processOrder', async (span) => {
    span.setAttribute('order.id', orderId);

    try {
      const order = await tracer.startActiveSpan('fetchOrder', async (childSpan) => {
        const result = await Order.findById(orderId);
        childSpan.end();
        return result;
      });

      span.setAttribute('order.total', order.total);
      span.setStatus({ code: SpanStatusCode.OK });
      return order;
    } catch (err) {
      span.recordException(err);
      span.setStatus({ code: SpanStatusCode.ERROR, message: err.message });
      throw err;
    } finally {
      span.end();
    }
  });
}
```

---

### Q41. How do you implement a custom streaming API with Node.js?

```javascript
const { Transform, pipeline } = require('stream');
const { promisify }           = require('util');
const pipelineAsync           = promisify(pipeline);
const mongoose                = require('mongoose');

// ── Stream large MongoDB results as NDJSON ────────────────
app.get('/api/export/users', protect, async (req, res) => {
  res.setHeader('Content-Type', 'application/x-ndjson');
  res.setHeader('Content-Disposition', 'attachment; filename="users.ndjson"');

  const cursor = User.find().lean().cursor(); // MongoDB cursor (streaming)

  const transform = new Transform({
    objectMode: true,
    transform(doc, enc, callback) {
      this.push(JSON.stringify(doc) + '\n');
      callback();
    }
  });

  try {
    await pipelineAsync(cursor, transform, res);
  } catch (err) {
    if (!res.headersSent) res.status(500).json({ message: 'Export failed' });
  }
});

// ── Stream CSV export ─────────────────────────────────────
const { stringify } = require('csv-stringify'); // npm install csv-stringify

app.get('/api/export/orders.csv', protect, async (req, res) => {
  res.setHeader('Content-Type', 'text/csv');
  res.setHeader('Content-Disposition', 'attachment; filename="orders.csv"');

  const cursor = Order.find()
    .populate('userId', 'name email')
    .lean()
    .cursor();

  const csvStringifier = stringify({
    header:  true,
    columns: { _id: 'ID', 'userId.name': 'Customer', total: 'Total', status: 'Status', createdAt: 'Date' }
  });

  await pipelineAsync(cursor, csvStringifier, res);
});
```

---

### Q42. How do you implement a plugin system in Node.js?

```javascript
// ── Plugin manager ────────────────────────────────────────
class PluginManager {
  #plugins = new Map();
  #hooks   = new Map();

  register(plugin) {
    if (!plugin.name || !plugin.version) {
      throw new Error('Plugin must have name and version');
    }
    if (this.#plugins.has(plugin.name)) {
      throw new Error(`Plugin "${plugin.name}" already registered`);
    }

    this.#plugins.set(plugin.name, plugin);
    plugin.install?.(this); // Call plugin's install hook
    console.log(`Plugin installed: ${plugin.name}@${plugin.version}`);
  }

  addHook(hookName, fn) {
    if (!this.#hooks.has(hookName)) this.#hooks.set(hookName, []);
    this.#hooks.get(hookName).push(fn);
  }

  async runHook(hookName, context) {
    const fns = this.#hooks.get(hookName) || [];
    for (const fn of fns) {
      await fn(context); // Sequential — each fn can modify context
    }
    return context;
  }
}

// ── Example plugin: Audit Logger ──────────────────────────
const auditPlugin = {
  name: 'audit-logger', version: '1.0.0',
  install(manager) {
    manager.addHook('beforeCreate', async (ctx) => {
      console.log(`[Audit] Creating ${ctx.model}:`, ctx.data);
    });
    manager.addHook('afterCreate', async (ctx) => {
      await AuditLog.create({ action: 'create', model: ctx.model, docId: ctx.result._id });
    });
  }
};

// ── Usage ─────────────────────────────────────────────────
const pm = new PluginManager();
pm.register(auditPlugin);

async function createDocument(model, data) {
  const ctx = { model, data };
  await pm.runHook('beforeCreate', ctx);
  ctx.result = await mongoose.model(model).create(data);
  await pm.runHook('afterCreate', ctx);
  return ctx.result;
}
```

---

### Q43. How do you implement a circuit breaker pattern?

```javascript
// ── Circuit Breaker ───────────────────────────────────────
class CircuitBreaker {
  #state          = 'CLOSED'; // CLOSED, OPEN, HALF_OPEN
  #failureCount   = 0;
  #successCount   = 0;
  #lastFailure    = null;

  constructor(fn, {
    failureThreshold  = 5,
    successThreshold  = 2,
    timeout           = 60000   // 60s before trying again
  } = {}) {
    this.fn               = fn;
    this.failureThreshold = failureThreshold;
    this.successThreshold = successThreshold;
    this.timeout          = timeout;
  }

  async call(...args) {
    if (this.#state === 'OPEN') {
      if (Date.now() - this.#lastFailure < this.timeout) {
        throw new Error('Circuit is OPEN — service unavailable');
      }
      this.#state = 'HALF_OPEN';
    }

    try {
      const result = await this.fn(...args);

      if (this.#state === 'HALF_OPEN') {
        this.#successCount++;
        if (this.#successCount >= this.successThreshold) {
          this.#state        = 'CLOSED';
          this.#failureCount = 0;
          this.#successCount = 0;
          console.log('Circuit CLOSED — service recovered');
        }
      }
      return result;
    } catch (err) {
      this.#failureCount++;
      this.#lastFailure = Date.now();

      if (this.#failureCount >= this.failureThreshold) {
        this.#state = 'OPEN';
        console.error(`Circuit OPEN after ${this.#failureCount} failures`);
      }
      throw err;
    }
  }

  get state() { return this.#state; }
}

// Usage
const paymentBreaker = new CircuitBreaker(
  (data) => externalPaymentService.charge(data),
  { failureThreshold: 3, timeout: 30000 }
);

app.post('/api/payments', async (req, res) => {
  try {
    const result = await paymentBreaker.call(req.body);
    res.json(result);
  } catch (err) {
    res.status(503).json({ message: err.message, state: paymentBreaker.state });
  }
});
```

---

### Q44. How do you implement server-side caching strategies?

```javascript
// ── Multi-layer cache (L1: in-memory, L2: Redis) ──────────
const NodeCache = require('node-cache'); // npm install node-cache
const L1Cache   = new NodeCache({ stdTTL: 60, checkperiod: 120 }); // 1-minute in-memory

async function getWithCache(key, fetchFn, { l1TTL = 60, l2TTL = 300 } = {}) {
  // Check L1 (in-memory) — fastest
  const l1 = L1Cache.get(key);
  if (l1 !== undefined) return { data: l1, source: 'L1' };

  // Check L2 (Redis) — fast
  try {
    const l2 = await redisClient.get(key);
    if (l2) {
      const data = JSON.parse(l2);
      L1Cache.set(key, data, l1TTL); // Populate L1
      return { data, source: 'L2' };
    }
  } catch {}

  // Fetch from source (DB/API) — slowest
  const data = await fetchFn();
  L1Cache.set(key, data, l1TTL);
  await redisClient.setex(key, l2TTL, JSON.stringify(data));

  return { data, source: 'DB' };
}

// ── Cache stampede prevention (mutex) ─────────────────────
const locks = new Map();

async function getWithLock(key, fetchFn, ttl = 300) {
  const cached = await redisClient.get(key);
  if (cached) return JSON.parse(cached);

  // If another request is already fetching, wait for it
  if (locks.has(key)) return locks.get(key);

  const fetchPromise = fetchFn().then(async data => {
    await redisClient.setex(key, ttl, JSON.stringify(data));
    locks.delete(key);
    return data;
  }).catch(err => { locks.delete(key); throw err; });

  locks.set(key, fetchPromise);
  return fetchPromise;
}
```

---

### Q45. How do you implement advanced security with Node.js?

```javascript
const crypto = require('crypto');
const argon2 = require('argon2'); // npm install argon2 (better than bcrypt)

// ── Password hashing with Argon2 ─────────────────────────
async function hashPassword(password) {
  return argon2.hash(password, {
    type:        argon2.argon2id,
    memoryCost:  2 ** 16, // 64 MB
    timeCost:    3,
    parallelism: 1
  });
}

async function verifyPassword(hash, password) {
  return argon2.verify(hash, password);
}

// ── Encryption at rest ────────────────────────────────────
const ALGO = 'aes-256-gcm';
const KEY  = Buffer.from(process.env.ENCRYPTION_KEY, 'hex'); // 32 bytes

function encrypt(plaintext) {
  const iv         = crypto.randomBytes(12);
  const cipher     = crypto.createCipheriv(ALGO, KEY, iv);
  const encrypted  = Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
  const authTag    = cipher.getAuthTag();
  return { iv: iv.toString('hex'), data: encrypted.toString('hex'), tag: authTag.toString('hex') };
}

function decrypt({ iv, data, tag }) {
  const decipher = crypto.createDecipheriv(ALGO, KEY, Buffer.from(iv, 'hex'));
  decipher.setAuthTag(Buffer.from(tag, 'hex'));
  return Buffer.concat([decipher.update(Buffer.from(data, 'hex')), decipher.final()]).toString('utf8');
}

// ── HMAC signature verification (webhooks) ────────────────
function verifyWebhookSignature(payload, signature, secret) {
  const expected = crypto
    .createHmac('sha256', secret)
    .update(payload)
    .digest('hex');
  // Timing-safe comparison prevents timing attacks
  return crypto.timingSafeEqual(
    Buffer.from(signature, 'hex'),
    Buffer.from(expected,  'hex')
  );
}

// ── CSRF protection ───────────────────────────────────────
const csurf = require('csurf');
const csrfProtection = csurf({ cookie: { httpOnly: true, secure: true, sameSite: 'strict' } });
app.use(csrfProtection);
app.get('/api/csrf-token', (req, res) => res.json({ token: req.csrfToken() }));
```

---

## 🏗️ Production & Architecture

### Q46. How do you architect a MERN app for high availability?

```yaml
# docker-compose.production.yml
version: '3.9'
services:
  # ── API Servers (scaled) ───────────────────────────────
  api:
    build: ./server
    deploy:
      replicas: 3
      restart_policy: { condition: on-failure, max_attempts: 3 }
      update_config: { parallelism: 1, delay: 10s, order: start-first }
    environment:
      - NODE_ENV=production
      - MONGO_URI=mongodb://mongo1:27017,mongo2:27017,mongo3:27017/mydb?replicaSet=rs0
      - REDIS_URL=redis://redis-sentinel:26379
    depends_on: [mongo1, redis]
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  # ── Nginx Load Balancer ────────────────────────────────
  nginx:
    image: nginx:alpine
    ports: ["80:80", "443:443"]
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf
      - ./client/dist:/usr/share/nginx/html
      - ./ssl:/etc/ssl/certs
    depends_on: [api]

  # ── MongoDB Replica Set ────────────────────────────────
  mongo1:
    image: mongo:7
    command: mongod --replSet rs0 --bind_ip_all
    volumes: [mongo1_data:/data/db]
  mongo2:
    image: mongo:7
    command: mongod --replSet rs0 --bind_ip_all
    volumes: [mongo2_data:/data/db]

  # ── Redis Sentinel ─────────────────────────────────────
  redis:
    image: redis:alpine
    command: redis-server --appendonly yes
  redis-sentinel:
    image: redis:alpine
    command: redis-sentinel /etc/sentinel.conf

volumes:
  mongo1_data:
  mongo2_data:
```

```nginx
# nginx/nginx.conf
upstream api_servers {
  least_conn; # Load balancing algorithm
  server api:5000;
  keepalive 32;
}

server {
  listen 443 ssl http2;
  ssl_certificate     /etc/ssl/certs/cert.pem;
  ssl_certificate_key /etc/ssl/certs/key.pem;
  ssl_protocols       TLSv1.3;

  # Serve React app
  location / {
    root /usr/share/nginx/html;
    try_files $uri /index.html;
    expires 1y;
    add_header Cache-Control "public, immutable";
  }

  # Proxy API requests
  location /api/ {
    proxy_pass         http://api_servers;
    proxy_http_version 1.1;
    proxy_set_header   Connection "";
    proxy_set_header   Host $host;
    proxy_set_header   X-Real-IP $remote_addr;
  }
}
```

---

### Q47. How do you implement CI/CD for a MERN application?

```yaml
# .github/workflows/ci-cd.yml
name: MERN CI/CD Pipeline

on:
  push:   { branches: [main] }
  pull_request: { branches: [main] }

jobs:
  test:
    runs-on: ubuntu-latest
    services:
      mongodb:
        image: mongo:7
        ports: ['27017:27017']
      redis:
        image: redis:alpine
        ports: ['6379:6379']

    steps:
      - uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }

      - name: Install dependencies
        run: |
          npm ci --prefix server
          npm ci --prefix client

      - name: Lint
        run: |
          npm run lint --prefix server
          npm run lint --prefix client

      - name: Run server tests
        run: npm test --prefix server
        env:
          MONGO_TEST_URI: mongodb://localhost:27017/test_db
          JWT_SECRET: test_secret_key
          REDIS_URL: redis://localhost:6379

      - name: Build client
        run: npm run build --prefix client

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'

    steps:
      - uses: actions/checkout@v4

      - name: Build and push Docker images
        run: |
          echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
          docker build -t myapp/api:${{ github.sha }} ./server
          docker push myapp/api:${{ github.sha }}

      - name: Deploy to production
        uses: appleboy/ssh-action@v1
        with:
          host:     ${{ secrets.PROD_HOST }}
          username: ${{ secrets.PROD_USER }}
          key:      ${{ secrets.PROD_SSH_KEY }}
          script: |
            cd /app
            export IMAGE_TAG=${{ github.sha }}
            docker-compose pull
            docker-compose up -d --no-deps api
            docker-compose exec api node scripts/migrate.js
```

---

### Q48. How do you implement advanced monitoring and alerting?

```javascript
// ── Prometheus metrics ────────────────────────────────────
const promClient = require('prom-client'); // npm install prom-client

const register = new promClient.Registry();
promClient.collectDefaultMetrics({ register });

// Custom metrics
const httpDuration = new promClient.Histogram({
  name:    'http_request_duration_seconds',
  help:    'HTTP request duration in seconds',
  labelNames: ['method', 'route', 'status'],
  buckets: [0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1, 2, 5]
});

const activeUsers = new promClient.Gauge({
  name: 'active_users_total',
  help: 'Number of currently active users'
});

const orderCounter = new promClient.Counter({
  name: 'orders_total',
  help: 'Total number of orders',
  labelNames: ['status']
});

register.registerMetric(httpDuration);
register.registerMetric(activeUsers);
register.registerMetric(orderCounter);

// Middleware to track request duration
app.use((req, res, next) => {
  const end = httpDuration.startTimer();
  res.on('finish', () => {
    end({ method: req.method, route: req.route?.path || 'unknown', status: res.statusCode });
  });
  next();
});

// Metrics endpoint (scraped by Prometheus)
app.get('/metrics', async (req, res) => {
  res.setHeader('Content-Type', register.contentType);
  res.end(await register.metrics());
});

// Track business events
app.post('/api/orders', async (req, res) => {
  const order = await Order.create(req.body);
  orderCounter.inc({ status: order.status });
  res.status(201).json(order);
});
```

---

### Q49. How do you implement database connection pooling and advanced Mongoose configuration?

```javascript
const mongoose = require('mongoose');

// ── Advanced connection configuration ────────────────────
async function connectDB() {
  const options = {
    // Connection pool
    maxPoolSize:     10,   // Max 10 connections in pool
    minPoolSize:      2,   // Keep minimum 2 connections
    socketTimeoutMS: 45000,
    serverSelectionTimeoutMS: 5000,

    // Replica set / Atlas
    replicaSet:     'rs0',
    readPreference: 'secondaryPreferred', // Read from secondary when possible

    // Compression
    compressors: ['zlib'],

    // Monitoring
    monitorCommands: process.env.NODE_ENV === 'development'
  };

  mongoose.connection.on('connected',    () => logger.info('MongoDB connected'));
  mongoose.connection.on('disconnected', () => logger.warn('MongoDB disconnected'));
  mongoose.connection.on('error',        (err) => logger.error('MongoDB error:', err));

  // Log slow queries in development
  if (process.env.NODE_ENV === 'development') {
    mongoose.set('debug', (coll, method, query, doc) => {
      logger.debug(`Mongoose: ${coll}.${method}`, { query, doc });
    });
  }

  // Command monitoring for slow query detection
  mongoose.connection.on('commandStarted', (e) => {
    if (['find', 'aggregate', 'update'].includes(e.commandName)) {
      e._startTime = Date.now();
    }
  });
  mongoose.connection.on('commandSucceeded', (e) => {
    const duration = Date.now() - (e._startTime || 0);
    if (duration > 100) { // Log queries over 100ms
      logger.warn(`Slow query (${duration}ms): ${e.commandName}`, e.reply);
    }
  });

  await mongoose.connect(process.env.MONGO_URI, options);
}

// ── Retry logic with exponential backoff ─────────────────
async function connectWithRetry(maxAttempts = 5) {
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      await connectDB();
      return;
    } catch (err) {
      const delay = Math.min(1000 * 2 ** attempt, 30000); // Max 30s
      logger.error(`DB connection attempt ${attempt}/${maxAttempts} failed. Retrying in ${delay}ms...`);
      if (attempt === maxAttempts) throw err;
      await new Promise(r => setTimeout(r, delay));
    }
  }
}
```

---

### Q50. How do you build a complete MERN production checklist?

```javascript
// ── Environment validation ────────────────────────────────
// config/validateEnv.js
const requiredEnvVars = [
  'NODE_ENV', 'PORT', 'MONGO_URI', 'JWT_SECRET',
  'REDIS_URL', 'ENCRYPTION_KEY', 'VAPID_PUBLIC_KEY',
  'SMTP_HOST', 'SMTP_PORT', 'SMTP_USER', 'SMTP_PASS'
];

function validateEnv() {
  const missing = requiredEnvVars.filter(v => !process.env[v]);
  if (missing.length) {
    throw new Error(`Missing required environment variables: ${missing.join(', ')}`);
  }
  if (process.env.JWT_SECRET.length < 32) {
    throw new Error('JWT_SECRET must be at least 32 characters');
  }
}

// ── Security middleware stack ─────────────────────────────
function applySecurityMiddleware(app) {
  app.use(helmet());
  app.use(cors({ origin: process.env.ALLOWED_ORIGINS.split(','), credentials: true }));
  app.use(express.json({ limit: '10kb' }));        // Prevent large payload attacks
  app.use(mongoSanitize());
  app.use(xss());
  app.use(hpp());
  app.use('/api', globalRateLimiter);
  app.disable('x-powered-by'); // Don't reveal Express
}

// ── Startup sequence ──────────────────────────────────────
async function bootstrap() {
  validateEnv();

  await connectWithRetry();
  await redisClient.connect();

  applySecurityMiddleware(app);

  // Routes
  app.use('/api/v1/auth',     authRouter);
  app.use('/api/v1/users',    userRouter);
  app.use('/api/v1/products', productRouter);
  app.use('/api/v1/orders',   orderRouter);

  // Error handling (must be last)
  app.use(notFoundHandler);
  app.use(globalErrorHandler);

  const server = app.listen(process.env.PORT, () => {
    logger.info(`🚀 Server started`, {
      port:        process.env.PORT,
      environment: process.env.NODE_ENV,
      pid:         process.pid
    });
  });

  setupGracefulShutdown(server);
}

bootstrap().catch(err => {
  logger.error('Fatal: Failed to start application', err);
  process.exit(1);
});

/* ════════════════════════════════════════════════════════════
   MERN PRODUCTION CHECKLIST
   ════════════════════════════════════════════════════════════
   Security:
   ✅ Helmet.js security headers
   ✅ Rate limiting (global + per-route)
   ✅ Input sanitization (XSS, NoSQL injection, HPP)
   ✅ JWT with refresh token rotation
   ✅ Argon2 password hashing
   ✅ HTTPS / TLS 1.3
   ✅ CORS configured for production origins
   ✅ Secrets in environment variables (never in code)

   Performance:
   ✅ MongoDB indexes (compound, partial, TTL)
   ✅ Redis caching (multi-layer)
   ✅ React code splitting & lazy loading
   ✅ Gzip/Brotli compression
   ✅ CDN for static assets
   ✅ Connection pooling

   Reliability:
   ✅ MongoDB replica set
   ✅ Redis sentinel/cluster
   ✅ Graceful shutdown
   ✅ Health checks & readiness probes
   ✅ Retry with exponential backoff
   ✅ Circuit breaker for external services

   Observability:
   ✅ Structured logging (Winston + correlation IDs)
   ✅ Metrics (Prometheus + Grafana)
   ✅ Distributed tracing (OpenTelemetry)
   ✅ Error tracking (Sentry)

   Operations:
   ✅ Docker + docker-compose
   ✅ CI/CD pipeline (GitHub Actions)
   ✅ Database migrations
   ✅ Automated backups
   ✅ Environment variable validation on startup
   ════════════════════════════════════════════════════════════ */
```

---

## 📚 Advanced Concepts Summary

| Topic | Pattern |
|-------|---------|
| **MongoDB** | Transactions, Change Streams, Aggregation Facets, Cursor Pagination |
| **Express** | RBAC, Rate Limiting, Refresh Tokens, WebSockets, Redis Cache, Bull Queues |
| **React** | React Query, Virtual Lists, Compound Components, Error Boundaries, i18n |
| **Node.js** | Clustering, Microservices, Circuit Breaker, OpenTelemetry, Argon2 |
| **Production** | Docker HA, CI/CD, Prometheus, Connection Pooling, Security Checklist |

---

*Master these patterns to build production-grade MERN applications! 🔥*
