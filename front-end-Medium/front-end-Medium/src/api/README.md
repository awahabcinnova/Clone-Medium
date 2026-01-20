
# API Services - React API Client Layer

<div align="center">

[![React](https://img.shields.io/badge/react-%5E18.0-blue.svg)](https://reactjs.org/)
[![Axios](https://img.shields.io/badge/axios-http--client-red.svg)](https://axios-http.com/)
[![JavaScript](https://img.shields.io/badge/javascript-ES6%2B-yellow.svg)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

</div>

> Centralized API service layer providing clean abstractions for all backend communications in the Medium clone application.

## 📁 Directory Structure

```
api/
├── apiClient.js           # Base Axios instance with interceptors
├── authService.js         # Authentication-related API functions
├── postService.js         # Post-related API functions
├── commentService.js      # Comment-related API functions
├── userService.js         # User-related API functions
└── index.js               # Unified export of all services
```

## 🚀 Key Features

### HTTP Client Configuration
- **Axios Instance**: Custom-configured HTTP client
- **Base URL**: Centralized base URL management
- **Interceptors**: Request/response interceptors for auth headers
- **Error Handling**: Global error response handling

### Service Organization
- **Domain-Specific**: APIs grouped by domain (auth, post, user, comment)
- **CRUD Operations**: Complete Create, Read, Update, Delete operations
- **Type Safety**: JSDoc annotations for function signatures
- **Promise-Based**: Async/await compatible promise returns

### Authentication Integration
- **Token Injection**: Automatic JWT token injection
- **Token Refresh**: Automatic token refresh mechanism
- **Session Management**: Logout and session invalidation

## 🛠 API Service Examples

### Authentication Service
```javascript
import { authService } from './authService';

// User registration
const registerUser = async (userData) => {
  try {
    const response = await authService.register(userData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || 'Registration failed');
  }
};

// User login
const loginUser = async (credentials) => {
  try {
    const response = await authService.login(credentials);
    // Store token in localStorage or context
    localStorage.setItem('token', response.data.token);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || 'Login failed');
  }
};
```

### Post Service
```javascript
import { postService } from './postService';

// Get all posts
const getAllPosts = async (page = 1, limit = 10) => {
  try {
    const response = await postService.getPosts(page, limit);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || 'Failed to fetch posts');
  }
};

// Create a new post
const createPost = async (postData) => {
  try {
    const response = await postService.createPost(postData);
    return response.data;
  } catch (error) {
    throw new Error(error.response?.data?.message || 'Failed to create post');
  }
};
```

## 🔐 Security Features

### Interceptor Implementation
```javascript
// apiClient.js
import axios from 'axios';

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
});

// Request interceptor to add auth token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default apiClient;
```

### Token Management
- **Storage**: Secure token storage in localStorage
- **Expiration**: Automatic token expiration handling
- **Refresh**: Seamless token refresh without user interruption

## 🚀 Usage Patterns

### In React Components
```jsx
import React, { useState, useEffect } from 'react';
import { postService } from '../api';

const PostsList = () => {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchPosts = async () => {
      try {
        setLoading(true);
        const data = await postService.getPosts();
        setPosts(data.posts);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchPosts();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;

  return (
    <div>
      {posts.map(post => (
        <div key={post.id}>{post.title}</div>
      ))}
    </div>
  );
};
```

### Service Composition
```javascript
// Composing multiple API calls
import { postService, commentService } from '../api';

export const postWithComments = async (postId) => {
  try {
    const [post, comments] = await Promise.all([
      postService.getPostById(postId),
      commentService.getCommentsByPostId(postId)
    ]);
    
    return {
      ...post,
      comments: comments
    };
  } catch (error) {
    throw new Error(`Failed to load post with comments: ${error.message}`);
  }
};
```

## 🧪 Testing Strategies

### Service Testing
```javascript
// Example test for postService
import { postService } from './postService';
import axios from 'axios';

jest.mock('axios');

describe('Post Service', () => {
  it('should fetch posts', async () => {
    const mockPosts = [{ id: 1, title: 'Test Post' }];
    axios.get.mockResolvedValue({ data: { posts: mockPosts } });

    const result = await postService.getPosts();
    
    expect(result.data.posts).toEqual(mockPosts);
    expect(axios.get).toHaveBeenCalledWith('/posts');
  });
});
```

## 🚢 Production Considerations

### Error Handling
- **Network Errors**: Graceful handling of network failures
- **Server Errors**: Differentiation between client/server errors
- **Timeouts**: Configurable request timeouts
- **Retry Logic**: Automatic retry for transient failures

### Performance
- **Caching**: Intelligent caching strategies
- **Batching**: Efficient batching of related requests
- **Compression**: Response compression support
- **Connection Management**: Efficient connection pooling

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

---

<div align="center">

Part of the Medium Clone React Frontend Application

</div>