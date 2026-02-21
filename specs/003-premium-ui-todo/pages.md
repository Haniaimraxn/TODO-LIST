# Pages Specification: Premium Todo Application

**Feature Branch**: `003-premium-ui-todo`
**Created**: 2026-02-19
**Status**: Draft

---

## Page: Login

### Purpose
Authenticate returning users and provide secure access to their personal task management dashboard.

### URL Route
`/login`

### Layout Structure
```
┌─────────────────────────────────────┐
│           Navigation Bar            │
│         (Logo + Home Link)          │
├─────────────────────────────────────┤
│                                     │
│         ┌─────────────────┐         │
│         │                 │         │
│         │   Sign In       │         │
│         │                 │         │
│         │  [Email Input]  │         │
│         │  [Password]     │         │
│         │                 │         │
│         │  [Sign In Btn]  │         │
│         │                 │         │
│         │  Need account?  │         │
│         │  [Sign Up Link] │         │
│         │                 │         │
│         └─────────────────┘         │
│                                     │
└─────────────────────────────────────┘
```

### Components Required
- Navigation Bar (minimal, logo + home link)
- Login Form Card
- Email Input Field
- Password Input Field
- Primary Button (Sign In)
- Text Link (Sign Up)
- Error Message Display (conditional)
- Loading Spinner (during authentication)

### User Flow
1. User navigates to `/login`
2. If already authenticated, redirect to `/dashboard`
3. User enters email and password
4. User clicks "Sign In" button
5. System validates credentials
6. On success: redirect to `/dashboard`
7. On failure: display friendly error message

### Visual Design Notes

**Background**: Deep navy gradient (subtle radial gradient from center)

**Card Design**:
- Background: `#1E293B` (charcoal)
- Padding: 48px vertical, 40px horizontal
- Border radius: 12px
- Shadow: `shadow-xl`
- Max width: 420px
- Centered vertically and horizontally

**Typography**:
- Title: H1, 32px, weight 700, centered, `#F8FAFC`
- Labels: Body Small, 14px, weight 500, `#94A3B8`
- Input text: Body, 16px, `#F8FAFC`

**Input Fields**:
- Height: 48px
- Background: `#0F172A` (slightly darker than card)
- Border: 1px solid `#475569`
- Border radius: 8px
- Padding: 12px 16px
- Focus: Indigo border (`#6366F1`), subtle glow
- Transition: 200ms ease-out

**Sign In Button**:
- Height: 48px
- Background: Indigo gradient (`#6366F1` → `#8B5CF6`)
- Text: White, weight 600
- Border radius: 8px
- Hover: Subtle lift (-2px), enhanced shadow
- Active: Scale 0.98
- Full width

**Sign Up Link**:
- Text: "Don't have an account? **Sign up**"
- Link color: Indigo (`#6366F1`)
- Hover: Underline, slightly brighter

**Error State**:
- Background: Subtle red tint
- Border: 1px solid `#EF4444`
- Text: `#FCA5A5` (soft red)
- Icon: Warning triangle (left)
- Border radius: 8px
- Padding: 12px 16px
- Animation: Gentle fade-in + slide-down

**Animations**:
- Page load: Fade in (300ms)
- Card enter: Slide up from 16px below + fade (300ms)
- Input focus: Border color transition (200ms)
- Button hover: Lift + shadow (200ms)
- Error display: Fade in + slide down (200ms)
- Success redirect: Fade out (200ms)

### Responsive Behavior

**Mobile (< 640px)**:
- Card padding: 32px vertical, 24px horizontal
- Full width card with 16px margins
- Logo smaller (32px height)

**Tablet (641px - 1024px)**:
- Card padding: 40px vertical, 32px horizontal
- Centered with max-width 420px

**Desktop (1025px+)**:
- Card padding: 48px vertical, 40px horizontal
- Centered with max-width 420px

### Accessibility
- Auto-focus on email field on page load
- Enter key submits form
- Clear error messages with ARIA live region
- Visible focus indicators on all inputs
- Password field has show/hide toggle (eye icon)
- Proper label association (htmlFor)

### Edge Cases
- **Already logged in**: Auto-redirect to dashboard
- **Invalid credentials**: Generic error (security), don't reveal which field failed
- **Network error**: Friendly message with retry option
- **Token expired**: Clear message, pre-fill email if possible
- **Too many failed attempts**: Temporary lockout with countdown

---

## Page: Sign Up

### Purpose
Allow new users to create a secure account and begin using the todo application.

### URL Route
`/signup`

### Layout Structure
```
┌─────────────────────────────────────┐
│           Navigation Bar            │
│         (Logo + Home Link)          │
├─────────────────────────────────────┤
│                                     │
│         ┌─────────────────┐         │
│         │                 │         │
│         │  Create Account │         │
│         │                 │         │
│         │  [Email Input]  │         │
│         │  [Password]     │         │
│         │  [Confirm Pass] │         │
│         │                 │         │
│         │  [Create Account│         │
│         │       Button]   │         │
│         │                 │         │
│         │  Have account?  │         │
│         │  [Sign In Link] │         │
│         │                 │         │
│         └─────────────────┘         │
│                                     │
└─────────────────────────────────────┘
```

### Components Required
- Navigation Bar (minimal)
- Sign Up Form Card
- Email Input Field
- Password Input Field
- Confirm Password Input Field
- Primary Button (Create Account)
- Text Link (Sign In)
- Error Message Display
- Success Message Display
- Password Strength Indicator
- Loading Spinner

### User Flow
1. User navigates to `/signup`
2. If already authenticated, redirect to `/dashboard`
3. User enters email, password, and password confirmation
4. User clicks "Create Account" button
5. System validates input (client-side then server-side)
6. On success: create account, auto-login, redirect to `/dashboard`
7. On failure: display specific error message

### Visual Design Notes

**Card Design**: Same as login page (420px max-width, centered)

**Password Strength Indicator**:
- Position: Below password field
- Layout: Horizontal bar with labels
- Colors:
  - Weak: Red (`#EF4444`)
  - Medium: Amber (`#F59E0B`)
  - Strong: Teal (`#14B8A6`)
- Animation: Smooth color transition (300ms)
- Text: Body Small, 12px, weight 500

**Input Fields**: Same as login page

**Create Account Button**:
- Same styling as Sign In button
- Text: "Create Account"
- Gradient: Indigo to purple

**Sign In Link**:
- Text: "Already have an account? **Sign in**"
- Same styling as signup link on login page

**Error States**:
- Same as login page
- Specific messages for:
  - Email already registered
  - Password too weak
  - Passwords don't match
  - Invalid email format

**Success State** (before redirect):
- Brief success message
- Checkmark animation
- Fade out during redirect

**Animations**: Same as login page

### Responsive Behavior
Same breakpoints and adaptations as login page

### Accessibility
- Auto-focus on email field
- Enter key submits form
- Password strength announced to screen readers
- Clear error messages with ARIA live regions
- Visible focus indicators
- Password show/hide toggles

### Edge Cases
- **Email already registered**: Clear error with option to go to login
- **Weak password**: Show strength indicator, prevent submission
- **Passwords don't match**: Error on confirm field
- **Invalid email**: Inline validation error
- **Network error**: Friendly message with retry
- **Server error**: Generic error, log details internally

---

## Page: Dashboard (Task List)

### Purpose
Primary workspace where authenticated users view, manage, and interact with their personal tasks in a beautiful, motivating interface.

### URL Route
`/dashboard`

### Layout Structure
```
┌─────────────────────────────────────────────────────┐
│  Logo    Dashboard    Tasks    Settings      [User] │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Welcome back, [User]!              [+ Add Task]    │
│  You have X tasks remaining                         │
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │  ┌─────────────────────────────────────┐    │   │
│  │  │  ☐ Complete major project proposal   │    │   │
│  │  │     Due tomorrow • High priority     │    │   │
│  │  └─────────────────────────────────────┘    │   │
│  │  ┌─────────────────────────────────────┐    │   │
│  │  │  ☑ Review team feedback          ✓  │    │   │
│  │  │     Completed today                 │    │   │
│  │  └─────────────────────────────────────┘    │   │
│  │  ┌─────────────────────────────────────┐    │   │
│  │  │  ☐ Schedule client meeting           │    │   │
│  │  │     Due next week • Medium priority  │    │   │
│  │  └─────────────────────────────────────┘    │   │
│  │                                              │   │
│  │  [More tasks...]                             │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Components Required
- Navigation Bar (full)
- Welcome Header
- Progress Summary (task count, completion rate)
- Add Task Button (FAB or prominent button)
- Task List Container
- Task Card (multiple instances)
- Empty State (if no tasks)
- Loading Skeleton
- Toast Notifications
- User Menu Dropdown

### User Flow
1. User logs in successfully
2. Redirect to `/dashboard`
3. System fetches user's tasks
4. Display loading skeleton during fetch
5. Render task list with fade-in animation
6. User can interact with tasks (complete, edit, delete)
7. Real-time updates with optimistic UI

### Visual Design Notes

**Page Background**: `#0F172A` (deep navy)

**Navigation Bar**:
- Height: 64px
- Background: `#1E293B` with backdrop blur (glassmorphism)
- Border bottom: 1px solid `#475569`
- Padding: 0 32px
- Logo: 40px height
- Links: Body, weight 500, `#94A3B8`, hover `#F8FAFC`
- Active link: Indigo accent
- User avatar: 36px circle, indigo border

**Welcome Header**:
- Padding: 48px 32px 24px
- Title: H1, 32px, `#F8FAFC`
- Subtitle: Body Large, 18px, `#94A3B8`
- Add Task Button: Floating or inline, prominent

**Progress Summary**:
- Background: Subtle gradient card
- Padding: 24px
- Border radius: 12px
- Metrics: Large numbers (24px, weight 700), indigo accent
- Progress bar: Subtle, indigo fill, smooth animation

**Task List Container**:
- Max width: 800px (centered)
- Padding: 0 32px 48px
- Gap between cards: 16px

**Task Card Design**:
- Background: `#1E293B`
- Padding: 20px 24px
- Border radius: 12px
- Border: 1px solid `#334155` (subtle)
- Shadow: `shadow-md`
- Hover: `shadow-lg`, translateY(-2px), border accent (indigo)
- Transition: 200ms ease-out

**Task Card Content**:
- Checkbox: Custom design, 24px, indigo when checked
- Title: Body Large, 18px, `#F8FAFC`, weight 500
- Description: Body Small, 14px, `#94A3B8` (if present)
- Due date: Caption, 12px, `#94A3B8`, with calendar icon
- Priority badge: Small pill, color-coded (High=red, Medium=amber, Low=teal)
- Completed state: Strikethrough title, muted colors, checkmark icon

**Add Task Button (FAB)**:
- Position: Bottom right (fixed) or inline in header
- Size: 56px circle
- Background: Indigo gradient
- Icon: Plus, 24px, white
- Shadow: `shadow-lg`
- Hover: Scale 1.05, enhanced shadow
- Active: Scale 0.95

**Empty State**:
- Icon: Large, elegant illustration (clipboard, checkmark)
- Title: Display, 48px, `#F8FAFC`
- Message: Body Large, `#94A3B8`
- CTA Button: Prominent "Add Your First Task"
- Animation: Subtle float or pulse

**Loading Skeleton**:
- Match card layout exactly
- Background: `#334155` with subtle shimmer
- Animation: Shimmer effect (1.5s loop)
- Smooth fade to content when loaded

**Toast Notifications**:
- Position: Bottom right or top center
- Background: `#1E293B` with backdrop blur
- Border: 1px solid appropriate color
- Shadow: `shadow-xl`
- Border radius: 12px
- Padding: 16px 20px
- Icon: Status indicator
- Animation: Slide in from right (300ms), auto-dismiss (3s)

**Animations**:
- Page load: Fade in (300ms)
- Task list: Staggered fade in (50ms delay per card)
- Task complete: Checkmark draw + strikethrough (300ms)
- Task delete: Fade out + collapse (300ms)
- Task add: Slide in from top (300ms)
- Hover states: 200ms transitions
- Toast: Slide in/out (300ms)

### Responsive Behavior

**Mobile (< 640px)**:
- Navigation: Hamburger menu or simplified
- Welcome header: Stacked layout
- Task cards: Full width, 16px margins
- FAB: Bottom right, accessible thumb zone
- Empty state: Smaller icon, centered

**Tablet (641px - 1024px)**:
- Navigation: Full visible
- Task cards: Max width 700px, centered
- Two-column grid optional for many tasks

**Desktop (1025px+)**:
- Navigation: Full visible with all links
- Task cards: Max width 800px, centered
- Generous whitespace maintained

### Accessibility
- Skip to content link
- Keyboard navigation for all interactions
- Checkbox accessible via space/enter
- ARIA labels for all interactive elements
- Screen reader announcements for task updates
- Focus management for modals
- Proper heading hierarchy

### Edge Cases
- **No tasks**: Elegant empty state with clear CTA
- **Many tasks (100+)**: Pagination or infinite scroll, maintain performance
- **Loading error**: Friendly error with retry button
- **Offline**: Clear indicator, queue actions for sync
- **Concurrent edits**: Last-write-wins with notification
- **Session timeout**: Graceful redirect to login with state preservation

---

## Page: Task Detail / Edit

### Purpose
Allow users to view full task details and edit task properties in a focused, luxurious interface.

### URL Route
- View: `/task/:id`
- Edit: `/task/:id/edit` (or modal overlay)

### Layout Structure (Modal Approach)
```
┌─────────────────────────────────────────┐
│  ← Back          Edit Task         [✓]  │
├─────────────────────────────────────────┤
│                                         │
│  Title                                  │
│  ┌───────────────────────────────────┐  │
│  │ Complete major project proposal   │  │
│  └───────────────────────────────────┘  │
│                                         │
│  Description (optional)                 │
│  ┌───────────────────────────────────┐  │
│  │ Include budget breakdown and     │  │
│  │ timeline for Q2 deliverables...  │  │
│  │                                   │  │
│  └───────────────────────────────────┘  │
│                                         │
│  Due Date           Priority            │
│  ┌───────────────┐  ┌───────────────┐  │
│  │ 📅 Tomorrow   │  │ 🔴 High       │  │
│  └───────────────┘  └───────────────┘  │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │      [Save Changes]             │   │
│  └─────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

### Components Required
- Modal Overlay
- Modal Header (title, close button)
- Title Input Field
- Description Textarea
- Due Date Picker
- Priority Selector
- Save Button
- Delete Button (secondary)
- Cancel Button
- Confirmation Dialog (for delete)

### User Flow
1. User clicks on a task card OR edit icon
2. Modal opens with task details (or empty form for new task)
3. User modifies fields
4. User clicks "Save" or "Done"
5. Changes saved with optimistic update
6. Modal closes with smooth animation
7. Task card updates in list

### Visual Design Notes

**Modal Overlay**:
- Background: `rgba(15, 23, 42, 0.8)` (dark navy with opacity)
- Backdrop filter: blur(8px)
- Animation: Fade in (200ms)

**Modal Container**:
- Background: `#1E293B`
- Max width: 560px
- Padding: 0 (header has padding, content has padding)
- Border radius: 16px
- Shadow: `shadow-2xl`
- Animation: Slide up from 24px + scale (0.98 to 1), 300ms ease-out

**Modal Header**:
- Padding: 24px 32px
- Border bottom: 1px solid `#334155`
- Title: H2, 24px, weight 600, `#F8FAFC`
- Close button: Icon button, 32px, hover background `#334155`
- Back button: Icon + text, indigo color

**Modal Content**:
- Padding: 32px
- Gap between fields: 24px

**Title Input**:
- Same as login inputs
- Auto-focus on open
- Placeholder: "Task title"
- Full width

**Description Textarea**:
- Same styling as inputs
- Min height: 120px
- Resizable vertically
- Placeholder: "Add a description (optional)"
- Auto-expand as user types

**Due Date Picker**:
- Custom design (not browser default)
- Trigger: Full-width button with calendar icon
- Dropdown: Elegant calendar popover
- Selected date: Indigo background
- Today highlight: Subtle teal border
- Options: Today, Tomorrow, Next Week, Custom

**Priority Selector**:
- Segmented control or dropdown
- Options: Low (teal), Medium (amber), High (red)
- Selected: Filled background with icon
- Unselected: Outline style
- Icons: Appropriate priority indicators

**Save Button**:
- Primary button styling
- Full width or right-aligned
- Text: "Save Task" or "Create Task"
- Disabled state: Muted colors, not-allowed cursor

**Delete Button**:
- Danger styling (red border or background)
- Position: Bottom left or in menu
- Requires confirmation

**Cancel Button**:
- Tertiary styling (text-only)
- Position: Next to save or top right

**Confirmation Dialog**:
- Overlay: Same as modal
- Container: Smaller (400px max)
- Title: "Delete this task?"
- Message: "This action cannot be undone"
- Buttons: Cancel (secondary), Delete (danger)
- Animation: Scale in (200ms)

**Animations**:
- Modal open: Slide up + scale (300ms)
- Modal close: Reverse (200ms)
- Field focus: Border transition (200ms)
- Save success: Checkmark + brief toast
- Delete: Fade out modal, collapse task card

### Responsive Behavior

**Mobile (< 640px)**:
- Full-screen modal (no overlay)
- Slide in from bottom
- Sticky save button at bottom
- Larger touch targets

**Tablet (641px - 1024px)**:
- Centered modal with 90% max-width
- Maintained padding

**Desktop (1025px+)**:
- Centered modal with 560px max-width
- Generous padding maintained

### Accessibility
- Focus trap inside modal
- Escape key closes modal
- ARIA modal role and labeling
- Auto-focus on first input
- Return focus to trigger element on close
- Screen reader announcements for save/delete

### Edge Cases
- **New task**: Empty form, "Create Task" CTA
- **Invalid data**: Inline errors, prevent save
- **Network error**: Error toast, keep modal open
- **Concurrent modification**: Show conflict, offer resolution
- **Unsaved changes**: Prompt on close attempt
- **Delete confirmation**: Clear warning, easy cancel

---

## Page: Settings (Optional/Future)

### Purpose
Allow users to manage account settings, preferences, and app configuration.

### URL Route
`/settings`

### Sections (Future)
- Profile Settings (name, email)
- Password Change
- Theme Preference (dark/light toggle)
- Notification Preferences
- Data Export
- Account Deletion

### Visual Design
Consistent with dashboard aesthetic, using settings-specific components (toggles, radio groups, form sections)

---

## Global Elements

### Navigation Bar

**Structure**:
- Logo (left)
- Primary navigation links (center)
- User menu (right)

**Styling**:
- Height: 64px
- Background: `#1E293B` with backdrop blur
- Border bottom: 1px solid `#475569`
- Padding: 0 32px
- Sticky positioning

**Responsive**:
- Mobile: Hamburger menu or simplified
- Desktop: Full visible links

### User Menu

**Trigger**: Avatar or initials circle (36px)

**Dropdown Items**:
- Profile
- Settings
- Help
- Sign Out (danger styling)

**Styling**:
- Background: `#1E293B`
- Border: 1px solid `#334155`
- Shadow: `shadow-xl`
- Border radius: 12px
- Padding: 8px
- Item padding: 12px 16px
- Hover: Background `#334155`

---

## Page Transition Guidelines

### Between Pages
- Cross-fade: 200ms overlap
- Slide: Direction indicates hierarchy (right for forward, left for back)
- Maintain scroll position when returning

### Within App
- Modal: Slide up (content), fade (overlay)
- Drawer: Slide from edge
- Inline expand: Smooth height transition

### Performance
- Target: 60 FPS throughout
- Use GPU-accelerated properties
- Avoid layout thrashing
- Preload next page resources when possible
