


# Source Code - React Application Core

<div align="center">

[![React](https://img.shields.io/badge/react-%5E18.0-blue.svg)](https://reactjs.org/)
[![JavaScript](https://img.shields.io/badge/javascript-ES6%2B-yellow.svg)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=flat&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)

</div>

> Core source code for the Medium clone React application with components, API services, and state management.

## 📁 Directory Structure

```
src/
├── api/                    # API clients and service functions
│   ├── apiClient.js        # Base API client configuration
│   ├── authService.js      # Authentication service functions
│   ├── postService.js      # Post-related API functions
│   ├── commentService.js   # Comment-related API functions
│   ├── userService.js      # User-related API functions
│   └── index.js            # API service exports
├── components/             # Reusable React components
│   ├── Header.jsx          # Navigation header component
│   ├── PostCard.jsx        # Post display card component
│   ├── LeftSidebar.jsx     # Left navigation sidebar
│   ├── EditProfileModal.jsx # Profile editing modal
│   ├── GoogleLoginButton.jsx # Google OAuth button
│   ├── ErrorBoundary.jsx   # Error boundary component
│   ├── ProtectedRoute.jsx  # Protected route wrapper
│   └── ...                 # Other reusable components
├── contexts/               # React Context providers
│   ├── AuthContext.jsx     # Authentication state management
│   └── SidebarContext.jsx  # Sidebar state management
├── pages/                  # Page-level components
│   ├── Home.jsx            # Home page with featured articles
│   ├── Login.jsx           # User login page
│   ├── Register.jsx        # User registration page
│   ├── Profile.jsx         # User profile page
│   ├── ArticleDetail.jsx   # Article detail page
│   ├── WriteStory.jsx      # Article creation page
│   ├── Following.jsx       # Following feed page
│   ├── Library.jsx         # User library page
│   ├── Stats.jsx           # Statistics page
│   ├── Stories.jsx         # Stories page
│   └── UserProfile.jsx     # Other user profiles
├── styles/                 # CSS styling files
│   ├── AuthStyles.css      # Authentication page styles
│   └── CommonStyles.css    # Common application styles
├── App.jsx                 # Main application component
├── main.jsx                # Application entry point
└── index.css               # Global CSS styles
```

## 🚀 Key Modules

### API Services
- **Modular Design**: Organized by domain (auth, post, comment, user)
- **Axios Integration**: HTTP client with interceptors
- **Error Handling**: Centralized error response handling
- **Authentication Headers**: Automatic JWT token injection

### Components
- **Reusable**: Designed for multiple use cases
- **Accessible**: Following accessibility best practices
- **Responsive**: Mobile-first responsive design
- **Modular**: Independent, self-contained units

### Contexts
- **State Management**: Centralized application state
- **Authentication**: User session and permissions
- **UI State**: Sidebar, modals, and layout states

### Pages
- **Route-Based**: One-to-one mapping with application routes
- **Feature-Rich**: Complete functionality for each section
- **Consistent UX**: Uniform user experience across pages

## 🏗️ Architecture Patterns

### Component Composition
```jsx
// Example of component composition
<AuthProvider>
  <SidebarProvider>
    <Header />
    <MainLayout>
      <PageComponent />
    </MainLayout>
  </SidebarProvider>
</AuthProvider>
```

### Service Abstraction
```javascript
// API service abstraction
import { postService } from '../api';

const HomePage = () => {
  const { data: posts, loading, error } = useAsync(postService.getAllPosts);
  
  return (
    <div>{/* Render posts */}</div>
  );
};
```

### Context Pattern
```javascript
// Using context for authentication
const { user, isAuthenticated, login } = useAuth();

if (!isAuthenticated) {
  return <LoginForm onLogin={login} />;
}
```

## 🎨 Styling Approach

### CSS Architecture
- **Modular**: Component-specific styles
- **Responsive**: Mobile-first approach with breakpoints
- **Consistent**: Shared color palette and typography
- **Maintainable**: Well-organized and documented styles

### Naming Conventions
- **BEM Methodology**: Block__Element--Modifier pattern
- **Semantic**: Meaningful class names
- **Consistent**: Uniform naming across components

## 🔐 Security Features

- **JWT Integration**: Secure token handling
- **Route Protection**: Protected route components
- **Input Sanitization**: XSS prevention measures
- **Secure Headers**: Proper HTTP header management

## ⚡ Performance Optimizations

- **Code Splitting**: Dynamic imports for route-based splitting
- **Memoization**: React.memo and useMemo for optimization
- **Lazy Loading**: Components loaded on demand
- **Optimized Images**: Proper image handling

## 🧪 Testing Strategy

### Component Testing
- **Unit Tests**: Individual component functionality
- **Integration Tests**: Component interactions
- **Snapshot Tests**: Visual regression prevention

### Service Testing
- **API Mocking**: Simulated API responses
- **State Testing**: Context and reducer tests
- **Hook Testing**: Custom hook functionality

## 🚢 Production Ready

- **Bundle Optimization**: Tree shaking and minification
- **Error Boundaries**: Graceful error handling
- **Loading States**: Smooth user experience
- **SEO Friendly**: Proper meta tags and structure

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

---

<div align="center">

Part of the Medium Clone React Frontend Application

</div>