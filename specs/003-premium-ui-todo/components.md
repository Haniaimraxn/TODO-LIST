# UI Components Specification: Premium Todo Application

**Feature Branch**: `003-premium-ui-todo`  
**Created**: 2026-02-19  
**Status**: Draft  
**Related**: specs/ui/ui-design-principles.md, specs/ui/pages.md

---

## Component Design Philosophy

All components must embody **luxurious minimalism** — every interaction should feel expensive, polished, and intentional. Components are designed with:

- **Glassmorphism First**: Backdrop blur, semi-transparent backgrounds, subtle borders
- **Micro-interactions**: Framer Motion spring physics, stagger animations, hover lift effects
- **Accessibility Built-in**: ARIA labels, keyboard navigation, focus indicators
- **Responsive by Default**: Mobile-first, fluid layouts, touch-friendly targets

---

## 1. Navbar / Header

### Purpose
Fixed top navigation bar providing branding, user identity, theme toggle, and quick access to account actions.

### Required Props
```typescript
interface NavbarProps {
  user?: {
    name: string;
    email: string;
    avatar?: string;
  };
  onLogout: () => void;
  onThemeToggle: () => void;
  isDarkMode: boolean;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// Container - Fixed glass header
<nav className="fixed top-0 left-0 right-0 z-100 h-16 
  bg-black/85 backdrop-blur-xl 
  border-b border-white/8 
  shadow-lg shadow-black/20">

// Logo section
<div className="flex items-center gap-3">
  <Logo className="h-10 w-auto" />
</div>

// User avatar with dropdown trigger
<button className="h-10 w-10 rounded-full 
  border-2 border-indigo-500 
  hover:border-indigo-400 
  transition-all duration-200 
  shadow-md shadow-indigo/20">
  <Avatar src={user.avatar} alt={user.name} />
</button>

// Theme toggle button
<button className="p-2 rounded-lg 
  hover:bg-white/10 
  transition-all duration-200">
  <MoonIcon className="w-5 h-5 text-gray-300" />
</button>

// Logout button
<button className="px-4 py-2 text-sm font-medium 
  text-gray-300 hover:text-white 
  hover:bg-white/10 rounded-lg 
  transition-all duration-200">
  Logout
</button>
```

### Framer Motion Variants/Transitions
```typescript
// Navbar container - slide down on mount
const navbarVariants = {
  hidden: { y: -100, opacity: 0 },
  visible: {
    y: 0,
    opacity: 1,
    transition: {
      duration: 0.4,
      ease: [0.33, 1, 0.68, 1]
    }
  }
};

// Logo - subtle float animation
const logoVariants = {
  rest: { y: 0 },
  hover: { y: -2, transition: { duration: 0.2 } }
};

// User avatar - scale on hover
const avatarVariants = {
  rest: { scale: 1 },
  hover: { 
    scale: 1.05, 
    boxShadow: "0 0 0 3px rgba(99, 102, 241, 0.3)",
    transition: { duration: 0.2, type: "spring", stiffness: 400 }
  }
};

// Theme toggle - rotate animation
const toggleVariants = {
  light: { rotate: 0, scale: 1 },
  dark: { rotate: 180, scale: 1 },
  hover: { scale: 1.1, transition: { duration: 0.15 } }
};

// Dropdown menu - scale in from top-right
const dropdownVariants = {
  hidden: { opacity: 0, scale: 0.95, y: -10 },
  visible: {
    opacity: 1,
    scale: 1,
    y: 0,
    transition: { duration: 0.2, ease: "easeOut" }
  },
  exit: {
    opacity: 0,
    scale: 0.95,
    y: -10,
    transition: { duration: 0.15 }
  }
};
```

### Accessibility Notes
- **ARIA Labels**: `aria-label="Main navigation"`, `aria-label="User menu"`, `aria-label="Toggle dark mode"`
- **Keyboard Navigation**: Tab through all interactive elements, Enter/Space to activate
- **Focus Indicators**: 2px indigo outline with 2px offset on all focusable elements
- **Screen Reader**: Announce theme change ("Dark mode enabled"), user dropdown open/close
- **Skip Link**: "Skip to main content" link at navbar start

---

## 2. TaskCard

### Purpose
Display individual task information with interactive checkbox, visual hierarchy, and hover effects that convey premium quality.

### Required Props
```typescript
interface TaskCardProps {
  task: {
    id: string;
    title: string;
    description?: string;
    isComplete: boolean;
    createdAt: string;
    priority?: 'low' | 'medium' | 'high';
    dueDate?: string;
  };
  onToggle: (id: string) => void;
  onClick: (id: string) => void;
  onDelete?: (id: string) => void;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// Card container - glassmorphic with hover lift
<article className="group relative 
  bg-black/30 backdrop-blur-lg 
  border border-white/5 
  rounded-xl p-6 
  shadow-lg shadow-teal/10
  hover:shadow-xl hover:shadow-teal/20
  transition-all duration-300 
  cursor-pointer overflow-hidden">

// Checkbox - custom animated toggle
<div className="flex items-start gap-4">
  <motion.div
    className={`w-6 h-6 rounded-lg border-2 flex items-center justify-center
    ${task.isComplete 
      ? 'bg-teal-500 border-teal-500' 
      : 'border-gray-500 hover:border-indigo-400'}`}
  >
    {task.isComplete && (
      <motion.svg
        initial={{ pathLength: 0 }}
        animate={{ pathLength: 1 }}
        transition={{ duration: 0.3, ease: "easeOut" }}
        className="w-4 h-4 text-white"
      >
        <path d="M4 8l4 4 8-8" stroke="currentColor" fill="none" strokeWidth="2"/>
      </motion.svg>
    )}
  </motion.div>

// Task title - bold, strikethrough if complete
<h3 className={`text-lg font-semibold flex-1
  ${task.isComplete 
    ? 'text-gray-500 line-through' 
    : 'text-gray-100'}`}>
  {task.title}
</h3>

// Description - truncated with fade
{task.description && (
  <p className="mt-2 text-sm text-gray-400 line-clamp-2">
    {task.description}
  </p>
)}

// Metadata - subtle, small
<div className="mt-4 flex items-center gap-3 text-xs text-gray-500">
  <span>Created {formatDate(task.createdAt)}</span>
  {task.priority && (
    <span className={`px-2 py-1 rounded-full font-medium
      ${task.priority === 'high' ? 'bg-red-500/20 text-red-400' : ''}
      ${task.priority === 'medium' ? 'bg-amber-500/20 text-amber-400' : ''}
      ${task.priority === 'low' ? 'bg-teal-500/20 text-teal-400' : ''}`}>
      {task.priority}
    </span>
  )}
</div>

// Delete button - appears on hover
<button className="absolute top-4 right-4 
  opacity-0 group-hover:opacity-100 
  p-2 text-gray-500 hover:text-red-400 
  hover:bg-red-500/10 rounded-lg 
  transition-all duration-200">
  <TrashIcon className="w-4 h-4" />
</button>
```

### Framer Motion Variants/Transitions
```typescript
// Card - hover lift + scale
const cardVariants = {
  rest: { 
    scale: 1, 
    y: 0,
    boxShadow: "0 4px 6px -1px rgba(0, 0, 0, 0.1)"
  },
  hover: { 
    scale: 1.02, 
    y: -4,
    boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.15)",
    transition: { duration: 0.3, type: "spring", stiffness: 300 }
  },
  tap: { 
    scale: 0.98,
    transition: { duration: 0.1 }
  }
};

// Checkbox - scale + color change
const checkboxVariants = {
  unchecked: { 
    scale: 1, 
    backgroundColor: "transparent",
    borderColor: "#6B7280"
  },
  checked: { 
    scale: 1.1,
    backgroundColor: "#14B8A6",
    borderColor: "#14B8A6",
    transition: { type: "spring", stiffness: 500, damping: 30 }
  }
};

// Card entrance - stagger fade in up
const cardEntranceVariants = {
  hidden: { opacity: 0, y: 24 },
  visible: {
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.4,
      ease: [0.33, 1, 0.68, 1]
    }
  }
};

// Delete button - fade in on hover
const deleteButtonVariants = {
  hidden: { opacity: 0, scale: 0.8 },
  visible: { 
    opacity: 1, 
    scale: 1,
    transition: { duration: 0.2 }
  }
};

// List - stagger children
const listVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.08,
      delayChildren: 0.1
    }
  }
};
```

### Accessibility Notes
- **ARIA Roles**: `role="listitem"`, `role="checkbox"`, `aria-checked={task.isComplete}`
- **Keyboard Navigation**: Tab to checkbox, Enter/Space to toggle, Enter to open details
- **Focus Indicators**: Indigo glow on checkbox and card (when focused)
- **Screen Reader**: Announce task title, completion status, priority, due date
- **Touch Targets**: Checkbox minimum 44x44px tap area

---

## 3. AddTaskButton (FAB) + Modal

### Purpose
Floating action button for quick task creation, opening a centered glass modal with task form.

### Required Props
```typescript
interface AddTaskButtonProps {
  onClick: () => void;
  label?: string;
}

interface AddTaskModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSubmit: (task: { title: string; description?: string }) => void;
  isLoading?: boolean;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// FAB Button - circular gradient
<button className="fixed bottom-8 right-8 
  w-14 h-14 rounded-full 
  bg-gradient-to-br from-indigo-500 to-teal-400 
  shadow-lg shadow-indigo/40 
  hover:shadow-xl hover:shadow-indigo/50
  flex items-center justify-center
  transition-all duration-300
  z-50">
  <PlusIcon className="w-7 h-7 text-white" />
</button>

// Modal Overlay - glass blur
<motion.div className="fixed inset-0 z-100 
  bg-black/75 backdrop-blur-2xl 
  flex items-center justify-center p-4">

// Modal Container - glass card
<motion.div className="relative w-full max-w-lg 
  bg-gray-900/90 backdrop-blur-xl 
  border border-white/10 
  rounded-2xl 
  shadow-2xl shadow-black/50
  overflow-hidden">

// Modal Header
<div className="px-8 py-6 border-b border-white/5">
  <h2 className="text-2xl font-bold text-gray-100">
    Create New Task
  </h2>
</div>

// Modal Body - Form
<form className="px-8 py-6 space-y-6">
  {/* Title Input */}
  <div className="relative">
    <input
      type="text"
      className="w-full px-4 py-3 
        bg-black/40 backdrop-blur 
        border border-gray-600 
        rounded-lg 
        text-gray-100 
        placeholder-gray-500
        focus:border-indigo-500 
        focus:ring-2 focus:ring-indigo-500/20 
        transition-all duration-200"
      placeholder="Task title (required)"
    />
  </div>

  {/* Description Input */}
  <div className="relative">
    <textarea
      rows={4}
      className="w-full px-4 py-3 
        bg-black/40 backdrop-blur 
        border border-gray-600 
        rounded-lg 
        text-gray-100 
        placeholder-gray-500
        focus:border-indigo-500 
        focus:ring-2 focus:ring-indigo-500/20 
        transition-all duration-200"
      placeholder="Description (optional)"
    />
  </div>
</form>

// Modal Footer - Actions
<div className="px-8 py-6 border-t border-white/5 flex gap-3 justify-end">
  <button className="px-6 py-2.5 
    text-gray-400 hover:text-gray-200 
    transition-colors duration-200">
    Cancel
  </button>
  <button className="px-6 py-2.5 
    bg-gradient-to-r from-indigo-500 to-teal-400 
    text-white font-medium rounded-lg 
    shadow-md shadow-indigo/30
    hover:shadow-lg hover:shadow-indigo/40
    transition-all duration-200">
    Create Task
  </button>
</div>
```

### Framer Motion Variants/Transitions
```typescript
// FAB - pulse animation when idle
const fabVariants = {
  rest: { 
    scale: 1,
    boxShadow: "0 10px 15px -3px rgba(99, 102, 241, 0.4)"
  },
  hover: { 
    scale: 1.1,
    boxShadow: "0 20px 25px -5px rgba(99, 102, 241, 0.5)",
    transition: { type: "spring", stiffness: 400, damping: 25 }
  },
  tap: { 
    scale: 0.95,
    transition: { duration: 0.1 }
  }
};

// Modal Overlay - fade in
const overlayVariants = {
  hidden: { opacity: 0 },
  visible: { 
    opacity: 1,
    transition: { duration: 0.3 }
  },
  exit: { 
    opacity: 0,
    transition: { duration: 0.2 }
  }
};

// Modal Container - scale + fade in from center
const modalVariants = {
  hidden: { 
    opacity: 0, 
    scale: 0.95, 
    y: 20,
  },
  visible: { 
    opacity: 1, 
    scale: 1, 
    y: 0,
    transition: { 
      duration: 0.4, 
      type: "spring", 
      stiffness: 300, 
      damping: 30 
    }
  },
  exit: { 
    opacity: 0, 
    scale: 0.95, 
    y: 20,
    transition: { duration: 0.2 }
  }
};

// Form inputs - stagger fade in
const formVariants = {
  hidden: { opacity: 0, y: 12 },
  visible: {
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.3,
      staggerChildren: 0.1
    }
  }
};

// Submit button - loading spinner
const submitButtonVariants = {
  rest: { scale: 1 },
  loading: { 
    scale: [1, 0.98, 1],
    transition: { repeat: Infinity, duration: 1 }
  }
};
```

### Accessibility Notes
- **ARIA Modal**: `role="dialog"`, `aria-modal="true"`, `aria-labelledby="modal-title"`
- **Focus Trap**: Focus trapped inside modal when open, return focus to FAB on close
- **Keyboard Navigation**: Escape key closes modal, Tab cycles through form fields
- **Screen Reader**: Announce "Create New Task dialog opened", form field labels
- **Touch Targets**: FAB minimum 44x44px, form inputs 48px height

---

## 4. EditTaskModal

### Purpose
Full-featured modal for editing existing tasks with validation, loading states, and error feedback.

### Required Props
```typescript
interface EditTaskModalProps {
  isOpen: boolean;
  onClose: () => void;
  task: {
    id: string;
    title: string;
    description?: string;
    priority?: string;
    dueDate?: string;
  };
  onSubmit: (updates: Partial<Task>) => void;
  isLoading?: boolean;
  error?: string | null;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// Modal Container - same glass recipe as AddTaskModal
<div className="relative w-full max-w-lg 
  bg-gray-900/90 backdrop-blur-xl 
  border border-white/10 
  rounded-2xl 
  shadow-2xl">

// Modal Header with close button
<div className="px-8 py-6 border-b border-white/5 
  flex items-center justify-between">
  <h2 className="text-2xl font-bold text-gray-100">
    Edit Task
  </h2>
  <button className="p-2 text-gray-500 hover:text-gray-200 
    hover:bg-white/5 rounded-lg transition-all duration-200">
    <XIcon className="w-5 h-5" />
  </button>
</div>

// Form with floating labels
<form className="px-8 py-6 space-y-6">
  {/* Title with validation */}
  <div className="relative">
    <input
      type="text"
      className={`w-full px-4 py-3 
        bg-black/40 backdrop-blur 
        border rounded-lg 
        text-gray-100 
        focus:ring-2 transition-all duration-200
        ${error 
          ? 'border-red-500 focus:border-red-500 focus:ring-red-500/20' 
          : 'border-gray-600 focus:border-indigo-500 focus:ring-indigo-500/20'}`}
      defaultValue={task.title}
    />
    {error && (
      <motion.p 
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        className="mt-2 text-sm text-red-400 flex items-center gap-2">
        <ExclamationIcon className="w-4 h-4" />
        {error}
      </motion.p>
    )}
  </div>

  {/* Priority Selector */}
  <div className="flex gap-2">
    {['low', 'medium', 'high'].map((priority) => (
      <button
        key={priority}
        className={`px-4 py-2 rounded-lg text-sm font-medium capitalize
          transition-all duration-200
          ${task.priority === priority
            ? priority === 'high' ? 'bg-red-500/20 text-red-400 border-red-500'
            : priority === 'medium' ? 'bg-amber-500/20 text-amber-400 border-amber-500'
            : 'bg-teal-500/20 text-teal-400 border-teal-500'
            : 'bg-black/40 text-gray-400 border-gray-600 hover:border-gray-500'}`}
      >
        {priority}
      </button>
    ))}
  </div>
</form>

// Footer with delete option
<div className="px-8 py-6 border-t border-white/5 
  flex items-center justify-between">
  <button className="text-red-400 hover:text-red-300 
    text-sm font-medium transition-colors duration-200">
    Delete Task
  </button>
  <div className="flex gap-3">
    <button className="px-6 py-2.5 
      text-gray-400 hover:text-gray-200 
      transition-colors duration-200">
      Cancel
    </button>
    <button className="px-6 py-2.5 
      bg-gradient-to-r from-indigo-500 to-teal-400 
      text-white font-medium rounded-lg 
      shadow-md shadow-indigo/30
      hover:shadow-lg hover:shadow-indigo/40
      disabled:opacity-50 disabled:cursor-not-allowed
      transition-all duration-200">
      Save Changes
    </button>
  </div>
</div>
```

### Framer Motion Variants/Transitions
```typescript
// Error message - shake animation
const errorVariants = {
  hidden: { opacity: 0, x: -20 },
  visible: { 
    opacity: 1, 
    x: 0,
    transition: { type: "spring", stiffness: 500, damping: 30 }
  }
};

// Input field - error shake
const inputErrorVariants = {
  error: { 
    x: [-2, 2, -2, 2, 0],
    transition: { duration: 0.4 }
  }
};

// Priority buttons - scale on select
const priorityVariants = {
  unselected: { scale: 1 },
  selected: { 
    scale: 1.05,
    transition: { type: "spring", stiffness: 400 }
  }
};

// Loading spinner - rotate
const spinnerVariants = {
  spin: { 
    rotate: 360,
    transition: { repeat: Infinity, duration: 1, ease: "linear" }
  }
};
```

### Accessibility Notes
- **ARIA Live**: Error messages in `aria-live="polite"` region
- **Form Validation**: `aria-invalid="true"` on error fields, `aria-describedby` for error text
- **Keyboard Navigation**: Tab through fields, Enter to submit, Escape to close
- **Focus Management**: Focus first input on open, return focus to trigger on close
- **Screen Reader**: Announce validation errors, loading state, success confirmation

---

## 5. EmptyState

### Purpose
Beautiful, encouraging state when user has no tasks, motivating them to create their first task.

### Required Props
```typescript
interface EmptyStateProps {
  title?: string;
  description?: string;
  ctaLabel?: string;
  onCtaClick: () => void;
  illustration?: 'confetti' | 'wave' | 'clipboard';
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// Container - centered with subtle gradient background
<div className="flex flex-col items-center justify-center 
  min-h-[60vh] 
  px-8 py-16
  text-center
  bg-gradient-to-b from-transparent to-indigo-500/5 
  rounded-2xl">

// Animated illustration
<div className="relative w-48 h-48 mb-8">
  {/* Confetti particles */}
  <motion.div 
    className="absolute inset-0"
    animate={{ rotate: 360 }}
    transition={{ duration: 20, repeat: Infinity, ease: "linear" }}
  >
    {[...Array(12)].map((_, i) => (
      <motion.div
        key={i}
        className="absolute w-2 h-2 rounded-full"
        style={{
          backgroundColor: ['#6366F1', '#14B8A6', '#F59E0B'][i % 3],
          left: `${Math.random() * 100}%`,
          top: `${Math.random() * 100}%`,
        }}
        animate={{ 
          y: [0, -30, 0],
          opacity: [0.5, 1, 0.5]
        }}
        transition={{ 
          duration: 2 + Math.random() * 2,
          repeat: Infinity,
          delay: Math.random() * 2
        }}
      />
    ))}
  </motion.div>
  
  {/* Main icon */}
  <div className="relative z-10 w-full h-full 
    flex items-center justify-center
    bg-gradient-to-br from-indigo-500/20 to-teal-400/20 
    backdrop-blur-lg 
    border border-white/10 
    rounded-full
    shadow-xl shadow-indigo/20">
    <ClipboardIcon className="w-20 h-20 text-indigo-400" />
  </div>
</div>

// Title - large, bold
<h3 className="text-3xl font-bold text-gray-100 mb-3">
  {title || "Start Your Day Strong"}
</h3>

// Description - encouraging
<p className="text-lg text-gray-400 max-w-md mb-8">
  {description || "Add your first task and begin your journey to productivity!"}
</p>

// CTA Button - prominent gradient
<button 
  onClick={onCtaClick}
  className="px-8 py-3.5 
    bg-gradient-to-r from-indigo-500 to-teal-400 
    text-white font-semibold rounded-xl 
    shadow-lg shadow-indigo/40
    hover:shadow-xl hover:shadow-indigo/50
    hover:scale-105
    transition-all duration-300">
  {ctaLabel || "Add Your First Task"}
</button>
```

### Framer Motion Variants/Transitions
```typescript
// Container - fade in up
const containerVariants = {
  hidden: { opacity: 0, y: 40 },
  visible: {
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.6,
      ease: [0.33, 1, 0.68, 1]
    }
  }
};

// Confetti - stagger float
const confettiVariants = {
  float: {
    y: [0, -30, 0],
    opacity: [0.5, 1, 0.5],
    transition: {
      duration: 3,
      repeat: Infinity,
      delay: Math.random() * 2
    }
  }
};

// Icon - subtle pulse
const iconVariants = {
  pulse: {
    scale: [1, 1.05, 1],
    transition: {
      duration: 3,
      repeat: Infinity,
      ease: "easeInOut"
    }
  }
};

// CTA Button - hover lift
const ctaVariants = {
  rest: { scale: 1, boxShadow: "0 10px 15px -3px rgba(99, 102, 241, 0.4)" },
  hover: { 
    scale: 1.05, 
    boxShadow: "0 20px 25px -5px rgba(99, 102, 241, 0.5)",
    transition: { type: "spring", stiffness: 400 }
  }
};
```

### Accessibility Notes
- **ARIA Live**: Announce when empty state appears
- **Keyboard Navigation**: Tab to CTA button, Enter to activate
- **Focus Indicators**: Indigo glow on CTA button
- **Screen Reader**: Descriptive alt text for illustration, clear CTA label
- **Reduced Motion**: Respect `prefers-reduced-motion` for confetti animation

---

## 6. LoadingSkeleton

### Purpose
Placeholder cards that shimmer while content loads, matching task card layout to reduce perceived wait time.

### Required Props
```typescript
interface LoadingSkeletonProps {
  count?: number; // Number of skeleton cards to show
  variant?: 'card' | 'list' | 'modal';
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// Skeleton container - stagger fade in
<div className="space-y-4">
  {[...Array(count || 3)].map((_, i) => (
    // Individual skeleton card
    <div key={i} className="
      bg-black/30 backdrop-blur-lg 
      border border-white/5 
      rounded-xl p-6 
      shadow-lg
      overflow-hidden">
      
      {/* Checkbox placeholder */}
      <div className="flex items-start gap-4">
        <div className="w-6 h-6 
          bg-gray-700/50 
          rounded-lg 
          animate-pulse" />
        
        {/* Content */}
        <div className="flex-1 space-y-3">
          {/* Title placeholder */}
          <div className="h-5 w-3/4 
            bg-gradient-to-r from-gray-700/50 via-gray-600/50 to-gray-700/50 
            rounded 
            animate-shimmer" 
            style={{ backgroundSize: '200% 100%' }} />
          
          {/* Description placeholder */}
          <div className="space-y-2">
            <div className="h-4 w-full 
              bg-gradient-to-r from-gray-700/50 via-gray-600/50 to-gray-700/50 
              rounded 
              animate-shimmer" 
              style={{ backgroundSize: '200% 100%' }} />
            <div className="h-4 w-5/6 
              bg-gradient-to-r from-gray-700/50 via-gray-600/50 to-gray-700/50 
              rounded 
              animate-shimmer" 
              style={{ backgroundSize: '200% 100%' }} />
          </div>
          
          {/* Metadata placeholder */}
          <div className="flex gap-2 pt-2">
            <div className="h-3 w-20 
              bg-gray-700/50 
              rounded-full 
              animate-pulse" />
            <div className="h-3 w-16 
              bg-gray-700/50 
              rounded-full 
              animate-pulse" />
          </div>
        </div>
      </div>
    </div>
  ))}
</div>
```

### Framer Motion Variants/Transitions
```typescript
// Skeleton cards - stagger fade in
const skeletonVariants = {
  hidden: { opacity: 0, y: 16 },
  visible: (i: number) => ({
    opacity: 1,
    y: 0,
    transition: {
      duration: 0.4,
      delay: i * 0.1,
      ease: [0.33, 1, 0.68, 1]
    }
  })
};

// Shimmer animation - gradient slide
const shimmerVariants = {
  shimmer: {
    backgroundPosition: ['200% 0', '-200% 0'],
    transition: {
      duration: 1.5,
      repeat: Infinity,
      ease: "linear"
    }
  }
};

// Pulse animation - opacity fade
const pulseVariants = {
  pulse: {
    opacity: [0.5, 1, 0.5],
    transition: {
      duration: 1.5,
      repeat: Infinity,
      ease: "easeInOut"
    }
  }
};
```

### Accessibility Notes
- **ARIA Live**: `aria-live="polite"` to announce loading state
- **Screen Reader**: Hidden from screen readers (`aria-hidden="true"`), actual content announced when loaded
- **Reduced Motion**: Simplify shimmer to simple pulse for `prefers-reduced-motion`
- **Focus Management**: Skip skeleton cards in tab order

---

## 7. Toast/Notification

### Purpose
Glassmorphic toast notifications for success, error, and warning feedback with auto-dismiss and smooth animations.

### Required Props
```typescript
interface ToastProps {
  id: string;
  type: 'success' | 'error' | 'warning' | 'info';
  message: string;
  duration?: number; // Auto-dismiss time in ms
  onDismiss: (id: string) => void;
}

interface ToastContainerProps {
  toasts: Toast[];
  position?: 'bottom-right' | 'top-center' | 'bottom-center';
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
// Toast Container - fixed position
<div className="fixed bottom-8 right-8 z-100 
  space-y-3 
  flex flex-col">

// Individual Toast - glass with accent border
<motion.div className="
  min-w-[320px] max-w-md 
  bg-gray-900/95 backdrop-blur-xl 
  border-l-4 
  ${toast.type === 'success' ? 'border-green-500' : ''}
  ${toast.type === 'error' ? 'border-red-500' : ''}
  ${toast.type === 'warning' ? 'border-amber-500' : ''}
  ${toast.type === 'info' ? 'border-indigo-500' : ''}
  border-y border-r border-white/10
  rounded-xl 
  shadow-2xl shadow-black/50
  p-4 
  flex items-center gap-3
  overflow-hidden">

// Icon with color
<div className={`flex-shrink-0 w-5 h-5
  ${toast.type === 'success' ? 'text-green-400' : ''}
  ${toast.type === 'error' ? 'text-red-400' : ''}
  ${toast.type === 'warning' ? 'text-amber-400' : ''}
  ${toast.type === 'info' ? 'text-indigo-400' : ''}`}>
  {toast.type === 'success' && <CheckCircleIcon />}
  {toast.type === 'error' && <XCircleIcon />}
  {toast.type === 'warning' && <ExclamationIcon />}
  {toast.type === 'info' && <InformationIcon />}
</div>

// Message
<p className="flex-1 text-sm text-gray-100">
  {toast.message}
</p>

// Dismiss button
<button className="flex-shrink-0 
  p-1 text-gray-500 hover:text-gray-300 
  transition-colors duration-200">
  <XIcon className="w-4 h-4" />
</button>

// Progress bar (for auto-dismiss)
<div className="absolute bottom-0 left-0 h-1 
  bg-gradient-to-r from-indigo-500 to-teal-400 
  rounded-full
  animate-shrink" 
  style={{ 
    width: '100%',
    animationDuration: `${duration}ms`
  }} />
</motion.div>
```

### Framer Motion Variants/Transitions
```typescript
// Toast entrance - slide from right
const toastEnterVariants = {
  hidden: { 
    opacity: 0, 
    x: 100,
    scale: 0.9
  },
  visible: { 
    opacity: 1, 
    x: 0,
    scale: 1,
    transition: { 
      duration: 0.3, 
      type: "spring", 
      stiffness: 400 
    }
  }
};

// Toast exit - slide down + fade
const toastExitVariants = {
  visible: { 
    opacity: 1, 
    y: 0,
    scale: 1
  },
  exit: { 
    opacity: 0, 
    y: 20,
    scale: 0.95,
    transition: { duration: 0.2 }
  }
};

// Progress bar - shrink width
const progressVariants = {
  shrink: {
    width: ['100%', '0%'],
    transition: {
      duration: duration / 1000,
      ease: "linear"
    }
  }
};

// Container - stagger when multiple
const containerVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.1
    }
  }
};
```

### Accessibility Notes
- **ARIA Live**: `aria-live="polite"` for info, `aria-live="assertive"` for errors
- **Auto-dismiss**: Minimum 5 seconds for reading, pause on hover
- **Keyboard Navigation**: Tab to dismiss button, Enter to dismiss manually
- **Screen Reader**: Announce toast type and message, dismiss confirmation
- **Focus Management**: Don't steal focus, but ensure dismiss is accessible

---

## 8. Button (Reusable)

### Purpose
Primary interaction element with multiple variants (primary, secondary, tertiary, danger) and consistent premium styling.

### Required Props
```typescript
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'tertiary' | 'danger';
  size?: 'sm' | 'md' | 'lg';
  isLoading?: boolean;
  disabled?: boolean;
  onClick?: () => void;
  children: React.ReactNode;
  icon?: React.ReactNode;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
<button className={`
  // Base layout
  inline-flex items-center justify-center gap-2
  font-semibold rounded-lg
  transition-all duration-200
  disabled:opacity-50 disabled:cursor-not-allowed
  
  // Primary - gradient
  ${variant === 'primary' && `
    bg-gradient-to-r from-indigo-500 to-teal-400
    text-white
    shadow-md shadow-indigo/30
    hover:shadow-lg hover:shadow-indigo/40
    hover:scale-105
  `}
  
  // Secondary - outline
  ${variant === 'secondary' && `
    bg-transparent
    border-2 border-indigo-500
    text-indigo-400
    hover:bg-indigo-500/10
    hover:scale-105
  `}
  
  // Tertiary - text only
  ${variant === 'tertiary' && `
    bg-transparent
    text-gray-400 hover:text-gray-200
    hover:bg-white/5
  `}
  
  // Danger - red
  ${variant === 'danger' && `
    bg-red-500/20
    border border-red-500
    text-red-400
    hover:bg-red-500/30
    hover:scale-105
  `}
  
  // Sizes
  ${size === 'sm' && 'px-4 py-2 text-sm'}
  ${size === 'md' && 'px-6 py-3 text-base'}
  ${size === 'lg' && 'px-8 py-4 text-lg'}
`}>
  {isLoading && (
    <motion.span
      animate={{ rotate: 360 }}
      transition={{ duration: 1, repeat: Infinity, ease: "linear" }}
    >
      <SpinnerIcon className="w-5 h-5" />
    </motion.span>
  )}
  {children}
</button>
```

### Framer Motion Variants/Transitions
```typescript
// Button - hover scale + shadow
const buttonVariants = {
  rest: { scale: 1 },
  hover: { 
    scale: 1.05,
    transition: { type: "spring", stiffness: 400, damping: 25 }
  },
  tap: { 
    scale: 0.95,
    transition: { duration: 0.1 }
  }
};

// Loading spinner - rotate
const spinnerVariants = {
  spin: {
    rotate: 360,
    transition: {
      duration: 1,
      repeat: Infinity,
      ease: "linear"
    }
  }
};
```

### Accessibility Notes
- **ARIA Disabled**: `aria-disabled="true"` when disabled
- **Keyboard Navigation**: Tab to focus, Enter/Space to activate
- **Focus Indicators**: 2px indigo outline with 2px offset
- **Screen Reader**: Announce button label, loading state if applicable
- **Touch Targets**: Minimum 44x44px tap area

---

## 9. Input (Reusable)

### Purpose
Form input with floating label, validation states, and premium glass styling.

### Required Props
```typescript
interface InputProps {
  label: string;
  type?: 'text' | 'email' | 'password' | 'textarea';
  value?: string;
  onChange?: (value: string) => void;
  error?: string | null;
  placeholder?: string;
  disabled?: boolean;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
<div className="relative">
  {/* Floating Label */}
  <label className={`
    absolute left-4 transition-all duration-200
    pointer-events-none
    ${value 
      ? 'top-2 text-xs bg-gray-900 px-2 text-indigo-400' 
      : 'top-1/2 -translate-y-1/2 text-gray-500'}`}>
    {label}
  </label>
  
  {/* Input Field */}
  <input
    type={type}
    value={value}
    onChange={(e) => onChange?.(e.target.value)}
    className={`
      w-full px-4 py-3
      bg-black/40 backdrop-blur
      border rounded-lg
      text-gray-100
      transition-all duration-200
      focus:ring-2
      ${error 
        ? 'border-red-500 focus:border-red-500 focus:ring-red-500/20' 
        : 'border-gray-600 focus:border-indigo-500 focus:ring-indigo-500/20'
      }
      disabled:opacity-50 disabled:cursor-not-allowed
    `}
  />
  
  {/* Error Message */}
  {error && (
    <motion.p
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      className="mt-2 text-sm text-red-400 flex items-center gap-2">
      <ExclamationIcon className="w-4 h-4" />
      {error}
    </motion.p>
  )}
</div>
```

### Framer Motion Variants/Transitions
```typescript
// Label - float up on focus/fill
const labelVariants = {
  floating: { 
    top: '0.5rem', 
    fontSize: '0.75rem',
    backgroundColor: '#111827',
    padding: '0 0.5rem',
    color: '#6366F1'
  },
  resting: { 
    top: '50%', 
    fontSize: '1rem',
    backgroundColor: 'transparent',
    padding: 0,
    color: '#6B7280'
  }
};

// Input - error shake
const inputErrorVariants = {
  shake: {
    x: [-2, 2, -2, 2, 0],
    transition: { duration: 0.4 }
  }
};

// Error message - fade in
const errorVariants = {
  hidden: { opacity: 0, y: -10 },
  visible: { 
    opacity: 1, 
    y: 0,
    transition: { duration: 0.2 }
  }
};
```

### Accessibility Notes
- **ARIA Labels**: `aria-label` or `aria-labelledby` for screen readers
- **Validation**: `aria-invalid="true"` on error, `aria-describedby` for error text
- **Keyboard Navigation**: Tab to focus, type normally
- **Focus Indicators**: Indigo ring on focus
- **Touch Targets**: Minimum 48px height

---

## 10. ProgressRing (Optional)

### Purpose
Circular completion indicator showing task completion percentage with animated gradient stroke.

### Required Props
```typescript
interface ProgressRingProps {
  percentage: number; // 0-100
  size?: 'sm' | 'md' | 'lg';
  animated?: boolean;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
<div className="relative inline-flex items-center justify-center">
  <svg className="w-24 h-24 transform -rotate-90">
    {/* Background circle */}
    <circle
      cx="48"
      cy="48"
      r="40"
      stroke="currentColor"
      strokeWidth="8"
      fill="none"
      className="text-gray-700/50"
    />
    
    {/* Progress circle - gradient */}
    <motion.circle
      cx="48"
      cy="48"
      r="40"
      stroke="url(#gradient)"
      strokeWidth="8"
      fill="none"
      strokeLinecap="round"
      initial={{ pathLength: 0 }}
      animate={{ pathLength: percentage / 100 }}
      transition={{ duration: 1, ease: "easeOut" }}
      style={{
        strokeDasharray: '251.2',
        strokeDashoffset: 251.2 * (1 - percentage / 100)
      }}
    />
    
    {/* Gradient definition */}
    <defs>
      <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stopColor="#6366F1" />
        <stop offset="100%" stopColor="#14B8A6" />
      </linearGradient>
    </defs>
  </svg>
  
  {/* Percentage text */}
  <span className="absolute text-lg font-bold text-gray-100">
    {percentage}%
  </span>
</div>
```

### Framer Motion Variants/Transitions
```typescript
// Ring - animate path length
const ringVariants = {
  animate: (percentage: number) => ({
    pathLength: percentage / 100,
    transition: {
      duration: 1,
      ease: "easeOut"
    }
  })
};

// Pulse on complete
const completeVariants = {
  pulse: {
    scale: [1, 1.1, 1],
    transition: {
      duration: 0.5,
      repeat: 3
    }
  }
};
```

### Accessibility Notes
- **ARIA Value**: `role="progressbar"`, `aria-valuenow`, `aria-valuemin`, `aria-valuemax`
- **Screen Reader**: Announce percentage complete
- **Reduced Motion**: Simplify animation for `prefers-reduced-motion`
- **Color Contrast**: Ensure percentage text meets WCAG standards

---

## 11. FilterSegmented

### Purpose
Segmented control for filtering tasks by status (all/pending/completed) with glass background and smooth transitions.

### Required Props
```typescript
interface FilterSegmentedProps {
  value: 'all' | 'pending' | 'completed';
  onChange: (value: 'all' | 'pending' | 'completed') => void;
}
```

### Style Classes (Tailwind + Glass Recipe)
```tsx
<div className="inline-flex 
  bg-black/30 backdrop-blur-lg 
  border border-white/10 
  rounded-xl 
  p-1 
  shadow-lg">
  
  {['all', 'pending', 'completed'].map((filter) => (
    <button
      key={filter}
      onClick={() => onChange(filter as any)}
      className={`
        px-6 py-2.5 rounded-lg text-sm font-medium capitalize
        transition-all duration-300
        ${value === filter
          ? 'bg-gradient-to-r from-indigo-500 to-teal-400 text-white shadow-md shadow-indigo/30'
          : 'text-gray-400 hover:text-gray-200 hover:bg-white/5'
        }
      `}>
      {filter}
    </button>
  ))}
</div>
```

### Framer Motion Variants/Transitions
```typescript
// Active indicator - slide background
const activeIndicatorVariants = {
  all: { x: 0 },
  pending: { x: '100%' },
  completed: { x: '200%' },
  transition: { type: "spring", stiffness: 400, damping: 30 }
};

// Button - scale on select
const buttonVariants = {
  inactive: { scale: 1 },
  active: { 
    scale: 1.05,
    transition: { type: "spring", stiffness: 400 }
  }
};
```

### Accessibility Notes
- **ARIA Selected**: `aria-selected` for each option
- **Keyboard Navigation**: Arrow keys to navigate, Enter/Space to select
- **Focus Indicators**: Indigo outline on focused option
- **Screen Reader**: Announce selected filter, total count if available

---

## Micro-interactions Guidelines (Framer Motion)

### Global Animation Principles

1. **Stagger Children**: Always use `staggerChildren` for lists
   ```typescript
   transition: {
     staggerChildren: 0.08,
     delayChildren: 0.1
   }
   ```

2. **Spring Physics**: Use spring for interactive elements
   ```typescript
   type: "spring",
   stiffness: 400,
   damping: 25
   ```

3. **Ease Out**: Use custom ease for entrances
   ```typescript
   ease: [0.33, 1, 0.68, 1]
   ```

4. **Duration Scale**:
   - Fast (150ms): Hover states, small transitions
   - Normal (300ms): Most animations, modals
   - Slow (500ms): Page transitions, complex sequences

### Component-Specific Patterns

| Component | Animation | Variants |
|-----------|-----------|----------|
| **TaskCard** | Hover lift + scale | `whileHover={{ scale: 1.02, y: -4 }}` |
| **Button** | Hover scale + tap | `whileHover={{ scale: 1.05 }}`, `whileTap={{ scale: 0.95 }}` |
| **Checkbox** | Scale + color | Custom path animation for checkmark |
| **Modal** | Scale + fade | `initial={{ opacity: 0, scale: 0.95 }}` |
| **Toast** | Slide in/out | `x: 100` to `x: 0` |
| **List** | Stagger fade up | `staggerChildren: 0.08` |

### AnimatePresence Usage

```typescript
// For add/remove animations
<AnimatePresence>
  {items.map(item => (
    <motion.div
      key={item.id}
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      exit={{ opacity: 0, x: 20 }}
      transition={{ duration: 0.2 }}
    >
      {item}
    </motion.div>
  ))}
</AnimatePresence>
```

---

## Implementation Notes

### Tailwind Configuration

Add custom animations to `tailwind.config.js`:

```javascript
module.exports = {
  theme: {
    extend: {
      animation: {
        shimmer: 'shimmer 1.5s linear infinite',
        shrink: 'shrink var(--duration) linear forwards',
      },
      keyframes: {
        shimmer: {
          '0%': { backgroundPosition: '200% 0' },
          '100%': { backgroundPosition: '-200% 0' },
        },
        shrink: {
          '0%': { width: '100%' },
          '100%': { width: '0%' },
        },
      },
    },
  },
}
```

### Framer Motion Setup

```typescript
// framer-motion.config.ts
export const defaultTransitions = {
  spring: { type: "spring", stiffness: 400, damping: 25 },
  easeOut: [0.33, 1, 0.68, 1],
  durations: {
    fast: 0.15,
    normal: 0.3,
    slow: 0.5,
  },
};
```

---

**Last Updated**: 2026-02-19  
**Feature Branch**: `003-premium-ui-todo`  
**Status**: Draft — Ready for Implementation
