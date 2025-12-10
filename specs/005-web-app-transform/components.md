# UI Components Specification

**Feature**: Reusable UI Components
**Created**: 2025-12-08
**Input**: Feature specification from `/specs/005-web-app-transform/spec.md`

## Component Overview

This specification defines the high-level reusable UI components for the multi-user todo web application. All components must be designed with responsive behavior following the mobile-first approach and follow accessibility standards.

## High-Level Reusable Components

### 1. TaskCard Component

**Purpose**: Display individual tasks in a card format with essential information and actions

**Props Interface**:
- `task`: Object containing task properties (id, title, description, completed, createdAt, updatedAt)
- `onToggleComplete`: Function to handle completion status toggle
- `onEdit`: Function to handle task editing
- `onDelete`: Function to handle task deletion
- `className`: Optional CSS class for styling variations

**Content**:
- Task title with strikethrough when completed
- Task description (truncated on mobile)
- Completion status indicator
- Action buttons (Edit, Delete) with icons
- Timestamp of creation/update

**Responsive Behavior**:
- Mobile: Full-width card with stacked elements and icons-only action buttons
- Tablet: Slightly wider card with icon-text action buttons
- Desktop: More detailed view with additional information and hover effects

### 2. TaskForm Component

**Purpose**: Form for creating and editing tasks

**Props Interface**:
- `initialData`: Optional task object for editing (undefined for new tasks)
- `onSubmit`: Function to handle form submission with task data
- `onCancel`: Function to handle form cancellation
- `submitLabel`: Label for the submit button ("Create Task" or "Update Task")

**Content**:
- Title input field (required)
- Description textarea (optional)
- Completed status checkbox
- Submit and Cancel buttons
- Form validation error display

**Responsive Behavior**:
- Mobile: Full-width inputs with vertical layout
- Tablet: Form with appropriate spacing and padding
- Desktop: Potentially expanded form with additional fields

### 3. AuthButton Component

**Purpose**: Standardized authentication action buttons (Sign In, Sign Up, Sign Out)

**Props Interface**:
- `variant`: Type of authentication action ("signin", "signup", "signout")
- `onClick`: Function to handle button click
- `disabled`: Boolean to disable the button
- `className`: Optional CSS class for styling variations

**Content**:
- Appropriate text based on variant
- Loading state indicator
- Icon based on action type
- Hover and active states

**Responsive Behavior**:
- Mobile: Full-width buttons on auth pages, compact versions in headers
- Tablet: Appropriately sized buttons with good touch targets
- Desktop: Standard button sizing with more interactive feedback

### 4. TaskList Component

**Purpose**: Container and display component for multiple TaskCard components

**Props Interface**:
- `tasks`: Array of task objects to display
- `onTaskUpdate`: Function to handle task updates
- `onTaskDelete`: Function to handle task deletion
- `filter`: Filter type ("all", "completed", "incomplete")
- `onFilterChange`: Function to handle filter change
- `isLoading`: Boolean to show loading state
- `emptyMessage`: Custom message to show when no tasks exist

**Content**:
- Filter controls (All, Completed, Incomplete)
- Sort controls
- List of TaskCard components
- Empty state message when no tasks match filter
- Loading skeleton when tasks are loading

**Responsive Behavior**:
- Mobile: Single-column task list with swipe actions
- Tablet: Potentially two-column layout for larger screens
- Desktop: Multi-column or expanded view with additional controls

### 5. PageHeader Component

**Purpose**: Consistent header section for all pages with navigation and user controls

**Props Interface**:
- `title`: Page title to display
- `showNav`: Boolean to show navigation controls
- `user`: Optional user object (when authenticated)
- `onSignOut`: Function to handle sign-out action

**Content**:
- Page title or logo
- Navigation menu (when authenticated)
- User profile dropdown (when authenticated)
- Authentication links (when not authenticated)

**Responsive Behavior**:
- Mobile: Collapsible menu, compact profile display
- Tablet: Optimized navigation layout
- Desktop: Full navigation with dropdown menus

### 6. InputField Component

**Purpose**: Reusable input component with consistent styling and validation

**Props Interface**:
- `label`: Label text for the input
- `type`: Input type ("text", "email", "password", etc.)
- `value`: Current input value
- `onChange`: Function to handle value changes
- `error`: Optional error message to display
- `required`: Boolean indicating if field is required
- `placeholder`: Placeholder text
- `className`: Optional CSS class for styling variations

**Content**:
- Input field with label
- Error message display when error is provided
- Required field indicator
- Appropriate input type handling (e.g., password masking)

**Responsive Behavior**:
- Mobile: Full-width inputs with appropriate spacing
- Tablet: Properly sized inputs with adequate touch targets
- Desktop: Consistent sizing with appropriate spacing

### 7. LoadingSpinner Component

**Purpose**: Consistent loading indicator for asynchronous operations

**Props Interface**:
- `size`: Size variant ("small", "medium", "large")
- `className`: Optional CSS class for styling variations

**Content**:
- Animated spinner element
- Accessible loading description

**Responsive Behavior**:
- Mobile: Appropriately sized spinner for mobile contexts
- Tablet: Standard sizing
- Desktop: Standard sizing

### 8. AlertDialog Component

**Purpose**: Standardized modal dialog for important user confirmations and alerts

**Props Interface**:
- `isOpen`: Boolean to control dialog visibility
- `title`: Title of the dialog
- `content`: Main content or message
- `confirmText`: Text for confirmation button
- `cancelText`: Text for cancel button
- `onConfirm`: Function to handle confirmation
- `onCancel`: Function to handle cancellation

**Content**:
- Dialog title
- Content area
- Confirm and Cancel buttons
- Close button (X) in the corner

**Responsive Behavior**:
- Mobile: Full-screen overlay dialogs with touch-friendly buttons
- Tablet: Appropriately sized modal dialogs
- Desktop: Standard modal dialogs with clear focus management

## Component Styling Requirements

### Design System
- Consistent color palette across all components
- Standardized typography scale
- Consistent spacing units (using Tailwind CSS classes)
- Consistent border radius and shadow values

### Responsive Behavior
- All components must implement mobile-first design
- Proper touch targets (minimum 44px)
- Appropriate spacing for different screen sizes
- Adaptive layouts based on available space

### Accessibility
- Proper ARIA attributes where needed
- Keyboard navigation support
- Focus management for interactive elements
- Screen reader compatibility
- Color contrast ratios meeting WCAG standards