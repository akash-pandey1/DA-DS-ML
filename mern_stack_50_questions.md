# 🚀 MERN Stack — 50 Basic Questions with Code Examples

> **MERN** = **M**ongoDB + **E**xpress.js + **R**eact.js + **N**ode.js

---

## 📦 TABLE OF CONTENTS

| Section | Questions |
|---------|-----------|
| [MongoDB](#-mongodb) | Q1 – Q10 |
| [Express.js](#-expressjs) | Q11 – Q20 |
| [React.js](#-reactjs) | Q21 – Q35 |
| [Node.js](#-nodejs) | Q36 – Q45 |
| [Full Stack Integration](#-full-stack-integration) | Q46 – Q50 |

---

## 🍃 MongoDB

### Q1. What is MongoDB and how do you connect it using Mongoose?

MongoDB is a NoSQL document-oriented database that stores data in JSON-like BSON format.

```javascript
// Install: npm install mongoose
const mongoose = require('mongoose');

mongoose.connect('mongodb://localhost:27017/mydb', {
  useNewUrlParser: true,
  useUnifiedTopology: true
})
.then(() => console.log('MongoDB Connected ✅'))
.catch(err => console.error('Connection Error ❌', err));
```

---

### Q2. How do you define a Mongoose Schema and Model?

```javascript
const mongoose = require('mongoose');

const userSchema = new mongoose.Schema({
  name:     { type: String, required: true },
  email:    { type: String, required: true, unique: true },
  age:      { type: Number, min: 0 },
  role:     { type: String, enum: ['admin', 'user'], default: 'user' },
  createdAt:{ type: Date, default: Date.now }
});

const User = mongoose.model('User', userSchema);
module.exports = User;
```

---

### Q3. How do you INSERT a document into MongoDB?

```javascript
const User = require('./models/User');

// Insert one document
const newUser = new User({ name: 'Alice', email: 'alice@example.com', age: 25 });
await newUser.save();

// OR using create()
const user = await User.create({ name: 'Bob', email: 'bob@example.com', age: 30 });
console.log('User created:', user);
```

---

### Q4. How do you FIND / READ documents from MongoDB?

```javascript
// Find all users
const allUsers = await User.find();

// Find with condition
const admins = await User.find({ role: 'admin' });

// Find one document
const user = await User.findOne({ email: 'alice@example.com' });

// Find by ID
const userById = await User.findById('64abc123def456');

// Select specific fields
const names = await User.find().select('name email -_id');

// Sort, limit, skip
const paginated = await User.find().sort({ name: 1 }).limit(10).skip(0);
```

---

### Q5. How do you UPDATE a document in MongoDB?

```javascript
// Update one by ID
await User.findByIdAndUpdate(
  '64abc123def456',
  { age: 26 },
  { new: true }  // returns updated document
);

// Update with operators
await User.updateOne(
  { email: 'alice@example.com' },
  { $set: { role: 'admin' }, $inc: { age: 1 } }
);

// Update many
await User.updateMany({ role: 'user' }, { $set: { active: true } });
```

---

### Q6. How do you DELETE a document in MongoDB?

```javascript
// Delete by ID
await User.findByIdAndDelete('64abc123def456');

// Delete one matching condition
await User.deleteOne({ email: 'alice@example.com' });

// Delete many
await User.deleteMany({ role: 'user' });
```

---

### Q7. How do you use MongoDB aggregation pipeline?

```javascript
const result = await User.aggregate([
  { $match: { role: 'user' } },               // Filter
  { $group: { _id: '$role', count: { $sum: 1 }, avgAge: { $avg: '$age' } } }, // Group
  { $sort: { count: -1 } },                   // Sort
  { $limit: 5 }                               // Limit
]);
console.log(result);
```

---

### Q8. How do you create relationships using populate (ref)?

```javascript
// Post schema referencing User
const postSchema = new mongoose.Schema({
  title:  String,
  author: { type: mongoose.Schema.Types.ObjectId, ref: 'User' }
});
const Post = mongoose.model('Post', postSchema);

// Create post with reference
const post = await Post.create({ title: 'Hello World', author: userId });

// Populate the reference
const populated = await Post.findById(post._id).populate('author', 'name email');
console.log(populated.author.name); // "Alice"
```

---

### Q9. How do you add indexes in Mongoose?

```javascript
const userSchema = new mongoose.Schema({
  email: { type: String, unique: true },  // Unique index
  name:  String
});

// Compound index
userSchema.index({ name: 1, createdAt: -1 });

// Text index for search
userSchema.index({ name: 'text', bio: 'text' });

// Query using text index
const results = await User.find({ $text: { $search: 'alice' } });
```

---

### Q10. How do you use Mongoose virtuals and middleware (hooks)?

```javascript
const userSchema = new mongoose.Schema({
  firstName: String,
  lastName:  String,
  password:  String
});

// Virtual property (not stored in DB)
userSchema.virtual('fullName').get(function () {
  return `${this.firstName} ${this.lastName}`;
});

// Pre-save middleware (e.g., hash password)
const bcrypt = require('bcrypt');
userSchema.pre('save', async function (next) {
  if (this.isModified('password')) {
    this.password = await bcrypt.hash(this.password, 10);
  }
  next();
});

const User = mongoose.model('User', userSchema);
```

---

## ⚡ Express.js

### Q11. What is Express.js and how do you create a basic server?

```javascript
// Install: npm install express
const express = require('express');
const app = express();

app.use(express.json());         // Parse JSON body
app.use(express.urlencoded({ extended: true })); // Parse form data

app.get('/', (req, res) => {
  res.send('Hello, Express! 🚀');
});

app.listen(5000, () => console.log('Server running on port 5000'));
```

---

### Q12. How do you define REST API routes in Express?

```javascript
// GET    - Read
app.get('/api/users', async (req, res) => {
  const users = await User.find();
  res.json(users);
});

// POST   - Create
app.post('/api/users', async (req, res) => {
  const user = await User.create(req.body);
  res.status(201).json(user);
});

// PUT    - Update
app.put('/api/users/:id', async (req, res) => {
  const user = await User.findByIdAndUpdate(req.params.id, req.body, { new: true });
  res.json(user);
});

// DELETE - Delete
app.delete('/api/users/:id', async (req, res) => {
  await User.findByIdAndDelete(req.params.id);
  res.json({ message: 'User deleted' });
});
```

---

### Q13. How do you use Express Router to organize routes?

```javascript
// routes/userRoutes.js
const express = require('express');
const router = express.Router();

router.get('/',    getAllUsers);
router.post('/',   createUser);
router.get('/:id', getUserById);
router.put('/:id', updateUser);
router.delete('/:id', deleteUser);

module.exports = router;

// server.js
const userRoutes = require('./routes/userRoutes');
app.use('/api/users', userRoutes);
```

---

### Q14. What is middleware in Express and how do you write one?

```javascript
// Built-in middleware
app.use(express.json());

// Third-party middleware
const cors = require('cors');
app.use(cors());

// Custom logger middleware
const logger = (req, res, next) => {
  console.log(`[${new Date().toISOString()}] ${req.method} ${req.url}`);
  next(); // MUST call next() to pass control
};
app.use(logger);

// Route-specific middleware
const authMiddleware = (req, res, next) => {
  if (!req.headers.authorization) {
    return res.status(401).json({ message: 'Unauthorized' });
  }
  next();
};
app.get('/protected', authMiddleware, (req, res) => res.send('Secret data'));
```

---

### Q15. How do you handle errors in Express?

```javascript
// Async error handler wrapper
const asyncHandler = fn => (req, res, next) => {
  Promise.resolve(fn(req, res, next)).catch(next);
};

app.get('/api/users/:id', asyncHandler(async (req, res) => {
  const user = await User.findById(req.params.id);
  if (!user) {
    const error = new Error('User not found');
    error.status = 404;
    throw error;
  }
  res.json(user);
}));

// Global error handling middleware (must have 4 params)
app.use((err, req, res, next) => {
  const statusCode = err.status || 500;
  res.status(statusCode).json({
    success: false,
    message: err.message || 'Internal Server Error'
  });
});
```

---

### Q16. How do you use query parameters and URL params?

```javascript
// URL Params → /api/users/123
app.get('/api/users/:id', (req, res) => {
  console.log(req.params.id); // "123"
  res.json({ id: req.params.id });
});

// Query Params → /api/users?page=2&limit=10&role=admin
app.get('/api/users', async (req, res) => {
  const { page = 1, limit = 10, role } = req.query;
  const filter = role ? { role } : {};
  const users = await User.find(filter)
    .limit(Number(limit))
    .skip((Number(page) - 1) * Number(limit));
  res.json(users);
});
```

---

### Q17. How do you implement JWT authentication in Express?

```javascript
const jwt = require('jsonwebtoken'); // npm install jsonwebtoken

// Generate token (on login)
app.post('/api/login', async (req, res) => {
  const { email, password } = req.body;
  const user = await User.findOne({ email });
  if (!user || !(await bcrypt.compare(password, user.password))) {
    return res.status(401).json({ message: 'Invalid credentials' });
  }
  const token = jwt.sign({ id: user._id, role: user.role }, process.env.JWT_SECRET, {
    expiresIn: '7d'
  });
  res.json({ token });
});

// Verify token middleware
const protect = (req, res, next) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) return res.status(401).json({ message: 'No token' });
  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET);
    next();
  } catch {
    res.status(401).json({ message: 'Invalid token' });
  }
};

app.get('/api/profile', protect, (req, res) => res.json(req.user));
```

---

### Q18. How do you handle file uploads with Multer?

```javascript
const multer = require('multer'); // npm install multer

const storage = multer.diskStorage({
  destination: (req, file, cb) => cb(null, 'uploads/'),
  filename:    (req, file, cb) => cb(null, `${Date.now()}-${file.originalname}`)
});

const upload = multer({
  storage,
  limits: { fileSize: 5 * 1024 * 1024 }, // 5MB
  fileFilter: (req, file, cb) => {
    if (file.mimetype.startsWith('image/')) cb(null, true);
    else cb(new Error('Only images allowed!'), false);
  }
});

// Single file upload
app.post('/api/upload', upload.single('avatar'), (req, res) => {
  res.json({ filename: req.file.filename, path: req.file.path });
});

// Multiple files
app.post('/api/upload-multiple', upload.array('photos', 5), (req, res) => {
  res.json({ files: req.files });
});
```

---

### Q19. How do you use environment variables in Express?

```javascript
// .env file
// PORT=5000
// MONGO_URI=mongodb://localhost:27017/mydb
// JWT_SECRET=supersecretkey

// Install: npm install dotenv
require('dotenv').config();

const PORT     = process.env.PORT || 5000;
const MONGO_URI = process.env.MONGO_URI;

mongoose.connect(MONGO_URI);
app.listen(PORT, () => console.log(`Running on port ${PORT}`));
```

---

### Q20. How do you enable CORS in Express?

```javascript
const cors = require('cors'); // npm install cors

// Allow all origins (development)
app.use(cors());

// Allow specific origins (production)
app.use(cors({
  origin: ['http://localhost:3000', 'https://myapp.com'],
  methods: ['GET', 'POST', 'PUT', 'DELETE'],
  allowedHeaders: ['Content-Type', 'Authorization'],
  credentials: true  // Allow cookies
}));
```

---

## ⚛️ React.js

### Q21. What is React and how do you create a React app?

React is a JavaScript library for building user interfaces using components.

```bash
# Create a new React app
npx create-react-app my-app
cd my-app
npm start

# OR with Vite (faster)
npm create vite@latest my-app -- --template react
cd my-app
npm install
npm run dev
```

```jsx
// src/App.jsx
function App() {
  return (
    <div>
      <h1>Hello, React! ⚛️</h1>
    </div>
  );
}
export default App;
```

---

### Q22. What are props and how do you use them?

```jsx
// Parent Component
function App() {
  return (
    <div>
      <UserCard name="Alice" age={25} isAdmin={true} />
      <UserCard name="Bob"   age={30} isAdmin={false} />
    </div>
  );
}

// Child Component — receives props
function UserCard({ name, age, isAdmin }) {
  return (
    <div className="card">
      <h2>{name}</h2>
      <p>Age: {age}</p>
      {isAdmin && <span className="badge">Admin</span>}
    </div>
  );
}
```

---

### Q23. How do you use the useState hook?

```jsx
import { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0);
  const [name,  setName]  = useState('');

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(prev => prev + 1)}>Increment</button>
      <button onClick={() => setCount(prev => prev - 1)}>Decrement</button>
      <button onClick={() => setCount(0)}>Reset</button>

      <input
        value={name}
        onChange={e => setName(e.target.value)}
        placeholder="Enter name"
      />
      <p>Hello, {name}!</p>
    </div>
  );
}
```

---

### Q24. How do you use the useEffect hook?

```jsx
import { useState, useEffect } from 'react';

function UserList() {
  const [users, setUsers]   = useState([]);
  const [loading, setLoading] = useState(true);

  // Runs once on mount (empty dependency array)
  useEffect(() => {
    fetch('/api/users')
      .then(res => res.json())
      .then(data => { setUsers(data); setLoading(false); });

    // Cleanup function (runs on unmount)
    return () => console.log('Component unmounted');
  }, []);

  // Runs when 'userId' changes
  useEffect(() => {
    console.log('Users updated:', users.length);
  }, [users]);

  if (loading) return <p>Loading...</p>;
  return <ul>{users.map(u => <li key={u._id}>{u.name}</li>)}</ul>;
}
```

---

### Q25. How do you use the useContext hook?

```jsx
import { createContext, useContext, useState } from 'react';

// 1. Create context
const AuthContext = createContext();

// 2. Provider component
export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);

  const login  = (userData) => setUser(userData);
  const logout = () => setUser(null);

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

// 3. Custom hook for easy access
export const useAuth = () => useContext(AuthContext);

// 4. Consume in any child component
function Navbar() {
  const { user, logout } = useAuth();
  return (
    <nav>
      <span>{user ? `Hi, ${user.name}` : 'Guest'}</span>
      {user && <button onClick={logout}>Logout</button>}
    </nav>
  );
}
```

---

### Q26. How do you use the useRef hook?

```jsx
import { useRef, useEffect } from 'react';

function InputFocus() {
  const inputRef = useRef(null);

  // Auto-focus on mount
  useEffect(() => {
    inputRef.current.focus();
  }, []);

  // Store mutable value without re-render
  const renderCount = useRef(0);
  renderCount.current++;

  return (
    <div>
      <input ref={inputRef} placeholder="Auto-focused!" />
      <p>Rendered {renderCount.current} times</p>
      <button onClick={() => inputRef.current.focus()}>Focus</button>
    </div>
  );
}
```

---

### Q27. How do you use the useReducer hook?

```jsx
import { useReducer } from 'react';

const initialState = { count: 0, step: 1 };

function reducer(state, action) {
  switch (action.type) {
    case 'INCREMENT': return { ...state, count: state.count + state.step };
    case 'DECREMENT': return { ...state, count: state.count - state.step };
    case 'RESET':     return initialState;
    case 'SET_STEP':  return { ...state, step: action.payload };
    default: throw new Error(`Unknown action: ${action.type}`);
  }
}

function Counter() {
  const [state, dispatch] = useReducer(reducer, initialState);

  return (
    <div>
      <p>Count: {state.count} | Step: {state.step}</p>
      <button onClick={() => dispatch({ type: 'INCREMENT' })}>+</button>
      <button onClick={() => dispatch({ type: 'DECREMENT' })}>-</button>
      <button onClick={() => dispatch({ type: 'RESET' })}>Reset</button>
      <input
        type="number"
        value={state.step}
        onChange={e => dispatch({ type: 'SET_STEP', payload: Number(e.target.value) })}
      />
    </div>
  );
}
```

---

### Q28. How do you fetch data from an API in React?

```jsx
import { useState, useEffect } from 'react';
import axios from 'axios'; // npm install axios

function Posts() {
  const [posts,   setPosts]   = useState([]);
  const [loading, setLoading] = useState(false);
  const [error,   setError]   = useState(null);

  useEffect(() => {
    const controller = new AbortController(); // Cancel on unmount

    const fetchPosts = async () => {
      setLoading(true);
      try {
        const { data } = await axios.get('/api/posts', {
          signal: controller.signal
        });
        setPosts(data);
      } catch (err) {
        if (!axios.isCancel(err)) setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchPosts();
    return () => controller.abort();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error)   return <div>Error: {error}</div>;
  return (
    <ul>
      {posts.map(post => <li key={post._id}>{post.title}</li>)}
    </ul>
  );
}
```

---

### Q29. How do you handle forms in React?

```jsx
import { useState } from 'react';
import axios from 'axios';

function RegisterForm() {
  const [formData, setFormData] = useState({ name: '', email: '', password: '' });
  const [errors,   setErrors]   = useState({});

  const handleChange = e => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const validate = () => {
    const errs = {};
    if (!formData.name)     errs.name     = 'Name is required';
    if (!formData.email)    errs.email    = 'Email is required';
    if (formData.password.length < 6) errs.password = 'Min 6 characters';
    return errs;
  };

  const handleSubmit = async e => {
    e.preventDefault();
    const errs = validate();
    if (Object.keys(errs).length) return setErrors(errs);
    await axios.post('/api/register', formData);
    alert('Registered successfully!');
  };

  return (
    <form onSubmit={handleSubmit}>
      <input name="name"     value={formData.name}     onChange={handleChange} placeholder="Name" />
      {errors.name     && <p className="error">{errors.name}</p>}
      <input name="email"    value={formData.email}    onChange={handleChange} placeholder="Email" />
      {errors.email    && <p className="error">{errors.email}</p>}
      <input name="password" value={formData.password} onChange={handleChange} placeholder="Password" type="password" />
      {errors.password && <p className="error">{errors.password}</p>}
      <button type="submit">Register</button>
    </form>
  );
}
```

---

### Q30. How does React Router work?

```jsx
// npm install react-router-dom
import { BrowserRouter, Routes, Route, Link, Navigate, useNavigate, useParams } from 'react-router-dom';

function App() {
  const isLoggedIn = false;

  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link>
        <Link to="/users">Users</Link>
      </nav>
      <Routes>
        <Route path="/"          element={<Home />} />
        <Route path="/users"     element={<UserList />} />
        <Route path="/users/:id" element={<UserDetail />} />
        <Route path="/dashboard" element={isLoggedIn ? <Dashboard /> : <Navigate to="/" />} />
        <Route path="*"          element={<NotFound />} />
      </Routes>
    </BrowserRouter>
  );
}

// Use params
function UserDetail() {
  const { id } = useParams();
  return <p>User ID: {id}</p>;
}

// Programmatic navigation
function LoginButton() {
  const navigate = useNavigate();
  return <button onClick={() => navigate('/dashboard')}>Go to Dashboard</button>;
}
```

---

### Q31. How do you use useMemo and useCallback for optimization?

```jsx
import { useState, useMemo, useCallback } from 'react';

function ExpensiveComponent({ items, onDelete }) {
  // useMemo — memoize expensive computation
  const total = useMemo(() => {
    console.log('Computing total...');
    return items.reduce((sum, item) => sum + item.price, 0);
  }, [items]); // Only recomputes when items change

  return (
    <div>
      <p>Total: ${total}</p>
      {items.map(item => (
        <div key={item.id}>
          {item.name}
          <button onClick={() => onDelete(item.id)}>Delete</button>
        </div>
      ))}
    </div>
  );
}

function Parent() {
  const [items, setItems] = useState([{ id: 1, name: 'Widget', price: 10 }]);
  const [count, setCount] = useState(0);

  // useCallback — memoize function reference
  const handleDelete = useCallback((id) => {
    setItems(prev => prev.filter(item => item.id !== id));
  }, []); // Function reference stays stable

  return (
    <div>
      <button onClick={() => setCount(c => c + 1)}>Re-render ({count})</button>
      <ExpensiveComponent items={items} onDelete={handleDelete} />
    </div>
  );
}
```

---

### Q32. How do you create a custom hook in React?

```jsx
import { useState, useEffect } from 'react';
import axios from 'axios';

// Custom hook for data fetching
function useFetch(url) {
  const [data,    setData]    = useState(null);
  const [loading, setLoading] = useState(true);
  const [error,   setError]   = useState(null);

  useEffect(() => {
    setLoading(true);
    axios.get(url)
      .then(res => { setData(res.data); setLoading(false); })
      .catch(err => { setError(err.message); setLoading(false); });
  }, [url]);

  return { data, loading, error };
}

// Custom hook for local storage
function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    const stored = localStorage.getItem(key);
    return stored ? JSON.parse(stored) : initialValue;
  });

  const setStoredValue = (val) => {
    setValue(val);
    localStorage.setItem(key, JSON.stringify(val));
  };

  return [value, setStoredValue];
}

// Usage
function App() {
  const { data: users, loading, error } = useFetch('/api/users');
  const [theme, setTheme] = useLocalStorage('theme', 'light');

  if (loading) return <p>Loading...</p>;
  if (error)   return <p>Error: {error}</p>;
  return <pre>{JSON.stringify(users, null, 2)}</pre>;
}
```

---

### Q33. How do you use React.memo and lazy loading?

```jsx
import { memo, lazy, Suspense } from 'react';

// React.memo — skip re-render if props unchanged
const UserCard = memo(function UserCard({ user }) {
  console.log('Rendering UserCard:', user.name);
  return <div>{user.name} — {user.email}</div>;
});

// Lazy loading — code splitting
const Dashboard = lazy(() => import('./pages/Dashboard'));
const Profile   = lazy(() => import('./pages/Profile'));

function App() {
  return (
    <Suspense fallback={<div>Loading page...</div>}>
      <Routes>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/profile"   element={<Profile />} />
      </Routes>
    </Suspense>
  );
}
```

---

### Q34. How do you manage global state with Redux Toolkit?

```javascript
// npm install @reduxjs/toolkit react-redux

// store/userSlice.js
import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import axios from 'axios';

export const fetchUsers = createAsyncThunk('users/fetchAll', async () => {
  const { data } = await axios.get('/api/users');
  return data;
});

const userSlice = createSlice({
  name: 'users',
  initialState: { list: [], loading: false, error: null },
  reducers: {
    addUser:    (state, action) => { state.list.push(action.payload); },
    removeUser: (state, action) => {
      state.list = state.list.filter(u => u._id !== action.payload);
    }
  },
  extraReducers: builder => {
    builder
      .addCase(fetchUsers.pending,   state => { state.loading = true; })
      .addCase(fetchUsers.fulfilled, (state, action) => {
        state.loading = false;
        state.list = action.payload;
      })
      .addCase(fetchUsers.rejected,  (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      });
  }
});

export const { addUser, removeUser } = userSlice.actions;
export default userSlice.reducer;

// store/index.js
import { configureStore } from '@reduxjs/toolkit';
import userReducer from './userSlice';
export const store = configureStore({ reducer: { users: userReducer } });

// Component usage
import { useDispatch, useSelector } from 'react-redux';
function UserList() {
  const dispatch = useDispatch();
  const { list, loading } = useSelector(state => state.users);
  useEffect(() => { dispatch(fetchUsers()); }, [dispatch]);
  if (loading) return <p>Loading...</p>;
  return <ul>{list.map(u => <li key={u._id}>{u.name}</li>)}</ul>;
}
```

---

### Q35. How do you handle conditional rendering and lists in React?

```jsx
function Dashboard({ user, notifications }) {
  const isAdmin = user?.role === 'admin';

  return (
    <div>
      {/* Conditional with && */}
      {isAdmin && <AdminPanel />}

      {/* Ternary operator */}
      {user ? <p>Welcome, {user.name}!</p> : <p>Please login.</p>}

      {/* Render a list */}
      <ul>
        {notifications.length > 0
          ? notifications.map(n => (
              <li key={n.id} className={n.read ? 'read' : 'unread'}>
                {n.message}
              </li>
            ))
          : <li>No notifications</li>
        }
      </ul>

      {/* Switch-like rendering */}
      {(() => {
        switch (user?.role) {
          case 'admin':  return <AdminPanel />;
          case 'editor': return <EditorPanel />;
          default:       return <UserPanel />;
        }
      })()}
    </div>
  );
}
```

---

## 🟢 Node.js

### Q36. What is Node.js and how do you create a basic HTTP server?

```javascript
// Built-in http module (no Express)
const http = require('http');

const server = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ message: 'Hello from Node.js!' }));
});

server.listen(3000, () => console.log('Server on http://localhost:3000'));
```

---

### Q37. What is the Node.js Event Loop? How does it work?

```javascript
console.log('1 — Start');

setTimeout(() => console.log('2 — setTimeout (macro-task)'), 0);

Promise.resolve().then(() => console.log('3 — Promise (micro-task)'));

process.nextTick(() => console.log('4 — nextTick (micro-task, runs first)'));

console.log('5 — End');

// Output order:
// 1 — Start
// 5 — End
// 4 — nextTick (micro-task, runs first)
// 3 — Promise (micro-task)
// 2 — setTimeout (macro-task)
```

---

### Q38. How do you work with the Node.js File System (fs)?

```javascript
const fs = require('fs');
const path = require('path');

// Async (non-blocking) — preferred
fs.readFile(path.join(__dirname, 'data.txt'), 'utf8', (err, data) => {
  if (err) throw err;
  console.log(data);
});

// Using promises (fs/promises)
const fsPromises = require('fs/promises');
async function readWrite() {
  const content = await fsPromises.readFile('input.txt', 'utf8');
  await fsPromises.writeFile('output.txt', content.toUpperCase());
  await fsPromises.appendFile('log.txt', `\nProcessed at ${new Date()}`);
  await fsPromises.unlink('temp.txt'); // Delete file
}
readWrite();
```

---

### Q39. How do you work with Node.js streams?

```javascript
const fs   = require('fs');
const zlib = require('zlib');

// Compress large file using streams (memory-efficient)
fs.createReadStream('large-file.txt')
  .pipe(zlib.createGzip())
  .pipe(fs.createWriteStream('large-file.txt.gz'))
  .on('finish', () => console.log('File compressed!'));

// Custom Transform stream
const { Transform } = require('stream');
const upperCaseTransform = new Transform({
  transform(chunk, encoding, callback) {
    this.push(chunk.toString().toUpperCase());
    callback();
  }
});

process.stdin.pipe(upperCaseTransform).pipe(process.stdout);
```

---

### Q40. How do you use Node.js modules (CommonJS vs ES Modules)?

```javascript
// ─── CommonJS (default in Node.js) ───────────────────────
// math.js
const add      = (a, b) => a + b;
const subtract = (a, b) => a - b;
module.exports = { add, subtract };

// app.js
const { add, subtract } = require('./math');
console.log(add(2, 3)); // 5

// ─── ES Modules (add "type": "module" in package.json) ───
// math.mjs
export const multiply = (a, b) => a * b;
export default function divide(a, b) { return a / b; }

// app.mjs
import divide, { multiply } from './math.mjs';
console.log(multiply(4, 5)); // 20
```

---

### Q41. How do you handle async operations — Callbacks, Promises, async/await?

```javascript
// 1. Callback (old way)
function fetchUserCallback(id, callback) {
  setTimeout(() => {
    if (id > 0) callback(null, { id, name: 'Alice' });
    else callback(new Error('Invalid ID'), null);
  }, 1000);
}
fetchUserCallback(1, (err, user) => {
  if (err) return console.error(err);
  console.log(user);
});

// 2. Promise
function fetchUserPromise(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      id > 0 ? resolve({ id, name: 'Alice' }) : reject(new Error('Invalid ID'));
    }, 1000);
  });
}
fetchUserPromise(1).then(console.log).catch(console.error);

// 3. Async/Await (modern, preferred)
async function getUser(id) {
  try {
    const user = await fetchUserPromise(id);
    console.log(user);
  } catch (err) {
    console.error(err.message);
  }
}
getUser(1);

// Parallel async calls
const [user, posts] = await Promise.all([
  fetchUser(id),
  fetchPosts(id)
]);
```

---

### Q42. How do you use Node.js EventEmitter?

```javascript
const { EventEmitter } = require('events');

class PaymentService extends EventEmitter {
  processPayment(amount) {
    console.log(`Processing $${amount}...`);
    if (amount > 0) this.emit('success', { amount, time: new Date() });
    else            this.emit('error', new Error('Invalid amount'));
  }
}

const payment = new PaymentService();

payment.on('success', data => console.log('Payment successful:', data));
payment.on('error',   err  => console.error('Payment failed:', err.message));

// Listen only once
payment.once('success', data => console.log('First payment done:', data.amount));

payment.processPayment(100); // Triggers 'success'
payment.processPayment(-5);  // Triggers 'error'
```

---

### Q43. How do you manage packages with npm?

```bash
# Initialize project
npm init -y

# Install dependencies
npm install express mongoose dotenv cors bcrypt jsonwebtoken

# Install dev dependencies
npm install -D nodemon eslint jest

# Update package
npm update mongoose

# Check outdated packages
npm outdated

# Run scripts (defined in package.json)
npm run dev
npm test
```

```json
// package.json scripts
{
  "scripts": {
    "start":   "node server.js",
    "dev":     "nodemon server.js",
    "test":    "jest --watchAll",
    "lint":    "eslint .",
    "build":   "npm run client-build"
  }
}
```

---

### Q44. How do you use child_process in Node.js?

```javascript
const { exec, spawn, execSync } = require('child_process');

// exec — run shell command, buffer output
exec('ls -la', (error, stdout, stderr) => {
  if (error) return console.error('Error:', error);
  console.log('Output:', stdout);
});

// spawn — stream large outputs
const ls = spawn('ls', ['-la', '/usr']);
ls.stdout.on('data', data => console.log(data.toString()));
ls.on('close', code => console.log('Process exited:', code));

// execSync — synchronous (blocks event loop)
const result = execSync('echo Hello World').toString().trim();
console.log(result); // "Hello World"
```

---

### Q45. How do you write tests in Node.js with Jest?

```javascript
// math.js
function add(a, b) { return a + b; }
function divide(a, b) {
  if (b === 0) throw new Error('Division by zero');
  return a / b;
}
module.exports = { add, divide };

// math.test.js
const { add, divide } = require('./math');

describe('Math Utils', () => {
  test('adds two numbers correctly', () => {
    expect(add(2, 3)).toBe(5);
    expect(add(-1, 1)).toBe(0);
  });

  test('divides two numbers', () => {
    expect(divide(10, 2)).toBe(5);
  });

  test('throws on division by zero', () => {
    expect(() => divide(10, 0)).toThrow('Division by zero');
  });
});

// Run: npx jest
```

---

## 🔗 Full Stack Integration

### Q46. How do you structure a MERN project?

```
mern-app/
├── client/                  # React frontend
│   ├── public/
│   ├── src/
│   │   ├── api/             # Axios API calls
│   │   ├── components/      # Reusable UI components
│   │   ├── context/         # React Context
│   │   ├── hooks/           # Custom hooks
│   │   ├── pages/           # Route-level components
│   │   ├── store/           # Redux slices
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
│
├── server/                  # Node/Express backend
│   ├── config/
│   │   └── db.js            # MongoDB connection
│   ├── controllers/         # Route handler logic
│   ├── middleware/          # Auth, error handlers
│   ├── models/              # Mongoose schemas
│   ├── routes/              # Express routers
│   ├── utils/               # Helpers & utilities
│   ├── server.js            # Entry point
│   └── package.json
│
├── .env
└── README.md
```

---

### Q47. How do you connect the React frontend with Express backend using Axios?

```javascript
// client/src/api/axiosConfig.js
import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:5000/api',
  timeout: 10000,
});

// Add auth token to every request
api.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Handle 401 globally
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default api;

// Usage in a component
import api from '../api/axiosConfig';
const { data } = await api.get('/users');
await api.post('/users', { name: 'Alice', email: 'alice@example.com' });
```

---

### Q48. How do you proxy API requests from React to Express in development?

```javascript
// Option 1: Vite proxy (vite.config.js)
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:5000',
        changeOrigin: true,
      }
    }
  }
});

// Option 2: CRA proxy (package.json in client/)
{
  "proxy": "http://localhost:5000"
}

// Option 3: Serve React build from Express (production)
// server.js
const path = require('path');
app.use(express.static(path.join(__dirname, '../client/dist')));
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, '../client/dist/index.html'));
});
```

---

### Q49. How do you implement a complete CRUD API flow in MERN?

```javascript
// ── SERVER: controllers/taskController.js ──────────────────
const Task = require('../models/Task');

exports.getTasks    = async (req, res) => { res.json(await Task.find({ user: req.user.id })); };
exports.createTask  = async (req, res) => { res.status(201).json(await Task.create({ ...req.body, user: req.user.id })); };
exports.updateTask  = async (req, res) => { res.json(await Task.findByIdAndUpdate(req.params.id, req.body, { new: true })); };
exports.deleteTask  = async (req, res) => { await Task.findByIdAndDelete(req.params.id); res.json({ message: 'Deleted' }); };

// ── CLIENT: hooks/useTasks.js ───────────────────────────────
import { useState, useEffect } from 'react';
import api from '../api/axiosConfig';

export function useTasks() {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    api.get('/tasks').then(res => setTasks(res.data));
  }, []);

  const createTask = async (data) => {
    const res = await api.post('/tasks', data);
    setTasks(prev => [...prev, res.data]);
  };

  const updateTask = async (id, data) => {
    const res = await api.put(`/tasks/${id}`, data);
    setTasks(prev => prev.map(t => t._id === id ? res.data : t));
  };

  const deleteTask = async (id) => {
    await api.delete(`/tasks/${id}`);
    setTasks(prev => prev.filter(t => t._id !== id));
  };

  return { tasks, createTask, updateTask, deleteTask };
}
```

---

### Q50. How do you deploy a MERN application?

```bash
# ── STEP 1: Build React frontend ──────────────────────────
cd client
npm run build   # Creates dist/ or build/ folder

# ── STEP 2: Set production environment variables ──────────
# .env (server)
NODE_ENV=production
PORT=5000
MONGO_URI=mongodb+srv://user:pass@cluster.mongodb.net/mydb
JWT_SECRET=your_very_long_secret_key_here

# ── STEP 3: Configure Express to serve React ──────────────
# server.js
if (process.env.NODE_ENV === 'production') {
  app.use(express.static(path.join(__dirname, '../client/dist')));
  app.get('*', (req, res) =>
    res.sendFile(path.join(__dirname, '../client/dist/index.html'))
  );
}

# ── STEP 4a: Deploy to Render.com ─────────────────────────
# render.yaml
# services:
#   - type: web
#     name: mern-app
#     env: node
#     buildCommand: npm install && cd client && npm install && npm run build
#     startCommand: node server/server.js

# ── STEP 4b: Deploy to Railway / Heroku ──────────────────
# Procfile
web: node server/server.js

# ── STEP 4c: Docker deployment ───────────────────────────
# Dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN cd client && npm install && npm run build
EXPOSE 5000
CMD ["node", "server/server.js"]
```

---

## 📚 Quick Reference Summary

| Topic | Key Concept |
|-------|------------|
| **MongoDB** | NoSQL, documents, Mongoose ODM, CRUD |
| **Express** | REST API, middleware, routing, JWT auth |
| **React** | Components, hooks (useState, useEffect, useContext) |
| **Node.js** | Event loop, async/await, streams, modules |
| **Integration** | Axios, CORS, proxy, full-stack deployment |

---

*Happy Coding! 🚀 — MERN Stack 50 Questions*
