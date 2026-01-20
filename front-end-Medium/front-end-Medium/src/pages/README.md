# React Pages - Application Views

<div align="center">

[![React](https://img.shields.io/badge/react-%5E18.0-blue.svg)](https://reactjs.org/)
[![JavaScript](https://img.shields.io/badge/javascript-ES6%2B-yellow.svg)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=flat&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)

</div>

> Page-level React components representing different views and routes in the Medium clone application with full functionality and responsive design.

## 📁 Directory Structure

```
pages/
├── Home.jsx                # Home page with featured articles
├── Home.css                # Home page styles
├── Login.jsx               # User login page
├── Login.css               # Login page styles
├── Register.jsx            # User registration page
├── Register.css            # Registration page styles
├── Profile.jsx             # User profile page
├── Profile.css             # Profile page styles
├── ArticleDetail.jsx       # Article detail page
├── ArticleDetail.css       # Article detail styles
├── WriteStory.jsx          # Article creation page
├── WriteStory.css          # Article creation styles
├── Following.jsx           # Following feed page
├── Following.css           # Following page styles
├── Library.jsx             # User library page
├── Library.css             # Library page styles
├── Stats.jsx               # Statistics page
├── Stats.css               # Statistics page styles
├── Stories.jsx             # Stories page
├── Stories.css             # Stories page styles
├── UserProfile.jsx         # Other user profiles
├── SearchResults.jsx       # Search results page
├── SearchResults.css       # Search results styles
└── ...                     # Other page components
```

## 🚀 Page Categories

### Authentication Pages
- **Login**: Secure user authentication
- **Register**: New user registration flow
- **Forgot Password**: Password recovery flow

### Content Pages
- **Home**: Featured articles and recommendations
- **ArticleDetail**: Individual article view with comments
- **WriteStory**: Article creation and editing interface
- **Stories**: Collection of stories view

### User Pages
- **Profile**: Current user profile management
- **UserProfile**: Other user profiles view
- **Library**: User's saved articles
- **Stats**: User statistics and analytics

### Social Pages
- **Following**: Feed of followed authors
- **SearchResults**: Search results display

## 🏗️ Page Architecture

### Page Component Structure
```jsx
// Example page component structure
import React, { useState, useEffect } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { postService } from '../api';
import PostCard from '../components/PostCard';

const HomePage = () => {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchPosts = async () => {
      try {
        const response = await postService.getPosts();
        setPosts(response.data.posts);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchPosts();
  }, []);

  const handlePostClick = (postId) => {
    navigate(`/article/${postId}`);
  };

  if (loading) return <div className="loading">Loading...</div>;
  if (error) return <div className="error">Error: {error}</div>;

  return (
    <div className="home-page">
      <header className="page-header">
        <h1>Discover Amazing Stories</h1>
      </header>
      <main className="content">
        {posts.map((post) => (
          <PostCard 
            key={post.id} 
            post={post} 
            onClick={handlePostClick} 
          />
        ))}
      </main>
    </div>
  );
};

export default HomePage;
```

### Route Integration
```jsx
// Example routing setup
import { Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';
import Profile from './pages/Profile';
import ProtectedRoute from './components/ProtectedRoute';

const AppRoutes = () => {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route 
        path="/profile" 
        element={
          <ProtectedRoute>
            <Profile />
          </ProtectedRoute>
        } 
      />
      {/* Additional routes */}
    </Routes>
  );
};
```

## 🎨 Page-Specific Styling

### Page Layout Pattern
```css
/* Home.css - Example page-specific styles */
.home-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

.page-header {
  text-align: center;
  margin-bottom: 2rem;
}

.page-header h1 {
  font-size: 2.5rem;
  color: #333;
  margin-bottom: 0.5rem;
}

.content {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.loading, .error {
  text-align: center;
  padding: 2rem;
  font-size: 1.2rem;
}
```

### Responsive Design
- **Mobile-First**: Styles starting from mobile and scaling up
- **Grid/Flexbox**: Modern CSS layout techniques
- **Media Queries**: Device-specific styling adjustments
- **Touch-Friendly**: Adequate touch targets for mobile devices

## 🔐 Security Features

### Route Protection
```jsx
import { Navigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const ProtectedRoute = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    return <div>Loading...</div>;
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return children;
};
```

### Input Validation
- **Form Validation**: Client-side validation for user inputs
- **Sanitization**: Cleaning user inputs before submission
- **CSRF Protection**: Token-based protection for form submissions

## ⚡ Performance Optimizations

### Data Fetching
```jsx
// Optimized data fetching with caching
import { useQuery } from 'react-query';

const HomePage = () => {
  const { data: posts, isLoading, error } = useQuery(
    'posts',
    postService.getPosts,
    {
      staleTime: 5 * 60 * 1000, // 5 minutes
      cacheTime: 10 * 60 * 1000, // 10 minutes
    }
  );

  if (isLoading) return <div>Loading...</div>;
  if (error) return <div>Error loading posts</div>;

  return (
    <div>
      {posts?.map(post => (
        <PostCard key={post.id} post={post} />
      ))}
    </div>
  );
};
```

### Code Splitting
```jsx
// Lazy loading of heavy pages
import { lazy, Suspense } from 'react';

const WriteStoryPage = lazy(() => import('./WriteStory'));
const StatsPage = lazy(() => import('./Stats'));

const App = () => {
  return (
    <Suspense fallback={<div>Loading page...</div>}>
      <Routes>
        <Route path="/write" element={<WriteStoryPage />} />
        <Route path="/stats" element={<StatsPage />} />
      </Routes>
    </Suspense>
  );
};
```

## 🧪 Testing Strategies

### Page Testing
```jsx
import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import HomePage from './HomePage';

// Mock API service
jest.mock('../api', () => ({
  postService: {
    getPosts: jest.fn().mockResolvedValue({ data: { posts: [] } })
  }
}));

describe('HomePage Component', () => {
  it('displays loading state initially', () => {
    render(
      <BrowserRouter>
        <HomePage />
      </BrowserRouter>
    );
    
    expect(screen.getByText('Loading...')).toBeInTheDocument();
  });

  it('displays posts after loading', async () => {
    const mockPosts = [
      { id: '1', title: 'Test Post', excerpt: 'Test Excerpt' }
    ];
    
    require('../api').postService.getPosts.mockResolvedValue({
      data: { posts: mockPosts }
    });

    render(
      <BrowserRouter>
        <HomePage />
      </BrowserRouter>
    );

    await waitFor(() => {
      expect(screen.queryByText('Loading...')).not.toBeInTheDocument();
      expect(screen.getByText('Test Post')).toBeInTheDocument();
    });
  });
});
```

## 🚀 SEO & Accessibility

### Meta Tags
```jsx
import { Helmet } from 'react-helmet';

const HomePage = () => {
  return (
    <>
      <Helmet>
        <title>Home - Medium Clone</title>
        <meta name="description" content="Discover amazing stories on our Medium clone" />
        <meta name="keywords" content="blog, articles, stories, medium" />
      </Helmet>
      {/* Page content */}
    </>
  );
};
```

### Accessibility Features
- **Semantic HTML**: Proper heading hierarchy and landmark elements
- **ARIA Attributes**: Enhanced accessibility for assistive technologies
- **Focus Management**: Proper keyboard navigation
- **Screen Reader**: Compatibility with screen readers

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

---

<div align="center">

Part of the Medium Clone React Frontend Application

</div>