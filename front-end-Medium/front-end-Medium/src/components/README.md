# React Components - UI Building Blocks

<div align="center">

[![React](https://img.shields.io/badge/react-%5E18.0-blue.svg)](https://reactjs.org/)
[![JavaScript](https://img.shields.io/badge/javascript-ES6%2B-yellow.svg)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=flat&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)

</div>

> Reusable React components forming the UI building blocks of the Medium clone application with consistent styling and functionality.

## 📁 Directory Structure

```
components/
├── Header.jsx              # Navigation header with search
├── Header.css              # Header component styles
├── PostCard.jsx            # Post display card component
├── PostCard.css            # Post card component styles
├── LeftSidebar.jsx         # Left navigation sidebar
├── LeftSidebar.css         # Sidebar component styles
├── EditProfileModal.jsx    # Profile editing modal component
├── EditProfileModal.css    # Modal component styles
├── GoogleLoginButton.jsx   # Google OAuth login button
├── GoogleLoginButton.css   # OAuth button styles
├── ErrorBoundary.jsx       # Error boundary component
├── ErrorBoundary.css       # Error boundary styles
├── ProtectedRoute.jsx      # Route protection wrapper
└── ...                     # Other reusable components
```

## 🚀 Component Categories

### Navigation Components
- **Header**: Top navigation with search functionality
- **LeftSidebar**: Left navigation sidebar with menu items
- **ProtectedRoute**: Route wrapper with authentication check

### Content Components
- **PostCard**: Display cards for blog posts
- **PostEditor**: Rich text editor for creating posts
- **CommentSection**: Comment display and creation

### Authentication Components
- **GoogleLoginButton**: OAuth login button
- **ProtectedRoute**: Route protection wrapper
- **ErrorBoundary**: Error handling component

### Modal Components
- **EditProfileModal**: Profile editing modal
- **ConfirmationModal**: Action confirmation dialogs

## 🏗️ Component Architecture

### Component Composition Pattern
```jsx
// Example of component composition
import React from 'react';
import Header from './Header';
import LeftSidebar from './LeftSidebar';

const Layout = ({ children }) => {
  return (
    <div className="app-layout">
      <Header />
      <div className="main-content">
        <LeftSidebar />
        <main className="content-area">
          {children}
        </main>
      </div>
    </div>
  );
};

export default Layout;
```

### Props Interface
```jsx
// Example component with well-defined props
/**
 * PostCard component displays a blog post preview
 * @param {Object} post - The post object
 * @param {string} post.id - Unique identifier
 * @param {string} post.title - Post title
 * @param {string} post.excerpt - Post excerpt
 * @param {string} post.author - Post author
 * @param {Date} post.createdAt - Creation date
 * @param {Function} onClick - Click handler function
 */
const PostCard = ({ post, onClick }) => {
  return (
    <article className="post-card" onClick={() => onClick(post.id)}>
      <h3 className="post-title">{post.title}</h3>
      <p className="post-excerpt">{post.excerpt}</p>
      <div className="post-meta">
        <span className="author">{post.author}</span>
        <time className="date">{post.createdAt.toLocaleDateString()}</time>
      </div>
    </article>
  );
};

export default PostCard;
```

## 🎨 Styling Approach

### CSS Modules Pattern
- **Scoped Styles**: Component-specific CSS classes
- **Naming Convention**: BEM methodology (Block__Element--Modifier)
- **Responsive Design**: Mobile-first approach with media queries
- **Consistency**: Shared variables and mixins

### Example Component with CSS
```jsx
// PostCard.jsx
import React from 'react';
import styles from './PostCard.css';

const PostCard = ({ post }) => {
  return (
    <article className={styles.card}>
      <h3 className={styles.title}>{post.title}</h3>
      <p className={styles.excerpt}>{post.excerpt}</p>
      <div className={styles.meta}>
        <span className={styles.author}>{post.author}</span>
        <time className={styles.date}>{post.createdAt.toLocaleDateString()}</time>
      </div>
    </article>
  );
};

export default PostCard;
```

```css
/* PostCard.css */
.card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 1rem;
  margin-bottom: 1rem;
  cursor: pointer;
  transition: box-shadow 0.2s ease;
}

.card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.title {
  font-size: 1.2rem;
  font-weight: bold;
  margin: 0 0 0.5rem 0;
  color: #333;
}

.excerpt {
  color: #666;
  line-height: 1.5;
  margin: 0 0 0.5rem 0;
}

.meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.9rem;
  color: #888;
}
```

## 🔐 Security Features

### XSS Prevention
- **Input Sanitization**: Safe rendering of user-generated content
- **Attribute Validation**: Proper validation of component props
- **Content Security**: Secure handling of dynamic content

### Prop Validation
```jsx
import PropTypes from 'prop-types';

PostCard.propTypes = {
  post: PropTypes.shape({
    id: PropTypes.string.isRequired,
    title: PropTypes.string.isRequired,
    excerpt: PropTypes.string.isRequired,
    author: PropTypes.string.isRequired,
    createdAt: PropTypes.instanceOf(Date).isRequired,
  }).isRequired,
  onClick: PropTypes.func,
};

PostCard.defaultProps = {
  onClick: () => {},
};
```

## ⚡ Performance Optimizations

### Memoization
```jsx
import React, { memo } from 'react';

const PostCard = memo(({ post, onClick }) => {
  return (
    <article className="post-card" onClick={() => onClick(post.id)}>
      <h3 className="post-title">{post.title}</h3>
      <p className="post-excerpt">{post.excerpt}</p>
      <div className="post-meta">
        <span className="author">{post.author}</span>
        <time className="date">{post.createdAt.toLocaleDateString()}</time>
      </div>
    </article>
  );
});

export default PostCard;
```

### Lazy Loading
```jsx
import React, { lazy, Suspense } from 'react';

const EditProfileModal = lazy(() => import('./EditProfileModal'));

const ProfilePage = () => {
  return (
    <div>
      {/* Other content */}
      <Suspense fallback={<div>Loading modal...</div>}>
        <EditProfileModal />
      </Suspense>
    </div>
  );
};
```

## 🧪 Testing Strategies

### Component Testing
```jsx
import React from 'react';
import { render, fireEvent, screen } from '@testing-library/react';
import PostCard from './PostCard';

describe('PostCard Component', () => {
  const mockPost = {
    id: '1',
    title: 'Test Post',
    excerpt: 'This is a test post',
    author: 'John Doe',
    createdAt: new Date(),
  };

  it('renders post information correctly', () => {
    render(<PostCard post={mockPost} />);
    
    expect(screen.getByText(mockPost.title)).toBeInTheDocument();
    expect(screen.getByText(mockPost.excerpt)).toBeInTheDocument();
    expect(screen.getByText(mockPost.author)).toBeInTheDocument();
  });

  it('calls onClick handler when clicked', () => {
    const mockOnClick = jest.fn();
    render(<PostCard post={mockPost} onClick={mockOnClick} />);
    
    fireEvent.click(screen.getByRole('article'));
    expect(mockOnClick).toHaveBeenCalledWith(mockPost.id);
  });
});
```

## 🚢 Best Practices

### Accessibility
- **Semantic HTML**: Proper use of HTML elements
- **ARIA Labels**: Accessible labels and descriptions
- **Keyboard Navigation**: Full keyboard support
- **Screen Reader**: Compatible with assistive technologies

### Maintainability
- **Single Responsibility**: Each component has one purpose
- **Props Over State**: Favor props over internal state when possible
- **Pure Functions**: Components as pure functions when possible
- **Documentation**: Clear JSDoc comments for props

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

---

<div align="center">

Part of the Medium Clone React Frontend Application

</div>