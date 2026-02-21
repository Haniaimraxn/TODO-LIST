# UI Design Principles: Premium Todo Application

**Feature Branch**: `003-premium-ui-todo`  
**Created**: 2026-02-19  
**Updated**: 2026-02-19  
**Status**: Draft  
**Related**: specs/overview.md, specs/pages.md, specs/components.md

---

## Design Philosophy

### Core Principle: Cinematic Luxurious Minimalism

The application must evoke **trust, calmness, and efficiency** through clean, spacious design that feels premium, expensive, and emotionally resonant. Every pixel must feel intentional and refined, creating an experience users want to return to daily.

**Design Mantra**: *"Expensive simplicity"* — where restraint creates elegance and every interaction feels polished to perfection.

### Non-Negotiable UI Rules

1. **Ultra-Premium Luxurious Minimalism**: Cinematic quality, emotional calm, feels expensive
2. **Generous Whitespace**: Golden ratio spacing with 8px scale rhythm, asymmetric balance where creative
3. **Subtle Glassmorphism**: Backdrop-blur, semi-transparent backgrounds, delicate borders
4. **Soft Inner Glows**: Subtle depth through layered lighting effects
5. **Micro-Interactions**: Hover scale (1.02-1.05) + shadow lift, smooth 300ms transitions
6. **Framer-Motion Animations**: Fade-in-up stagger on load/scroll, entrance animations
7. **Dark Mode Default**: Elegant light mode toggle support
8. **Shadcn/UI Inspired**: Clean, reusable components in pure Tailwind
9. **Lucide React Icons**: Subtle, consistent stroke weight
10. **Floating Labels**: Focused, clean inputs with validation feedback in red accents
11. **Hero-Like Dashboard**: Task overview with progress ring (optional), floating add button
12. **Beautiful Empty State**: Illustration or animation that motivates
13. **Perfect Responsiveness**: Mobile stacking, desktop grids

---

## Color Palette

### Primary Palette (Dark Mode - Default)

| Role | Token | Color | Usage |
|------|-------|-------|-------|
| **Background Primary** | `bg-primary` | `#0B0F19` (Deepest Navy) | Main app background, cinematic base |
| **Background Secondary** | `bg-secondary` | `#151B2B` (Rich Charcoal) | Cards, panels, elevated surfaces |
| **Background Tertiary** | `bg-tertiary` | `#1F2937` (Warm Slate) | Hover states, subtle depth, layered elements |
| **Background Elevated** | `bg-elevated` | `#243045` (Deep Ocean) | Floating elements, FAB, modals |
| **Accent Primary** | `accent-primary` | `#6366F1` (Vibrant Indigo) | Primary actions, active states, key highlights |
| **Accent Primary Hover** | `accent-primary-hover` | `#818CF8` (Soft Indigo) | Button hover, interactive states |
| **Accent Secondary** | `accent-secondary` | `#14B8A6` (Vibrant Teal) | Success states, completion indicators |
| **Accent Secondary Hover** | `accent-secondary-hover` | `#2DD4BF` (Bright Teal) | Success hover states |
| **Text Primary** | `text-primary` | `#F8FAFC` (Crisp White) | Primary text, headings, high emphasis |
| **Text Secondary** | `text-secondary` | `#94A3B8` (Soft Silver) | Secondary text, descriptions, medium emphasis |
| **Text Tertiary** | `text-tertiary` | `#64748B` (Muted Gray) | Placeholders, captions, low emphasis |
| **Border Subtle** | `border-subtle` | `#334155` (Ghost Border) | Dividers, card borders, input borders |
| **Border Emphasis** | `border-emphasis` | `#475569` (Visible Border) | Active states, focus rings |
| **Danger** | `danger` | `#EF4444` (Soft Red) | Destructive actions, errors, validation |
| **Danger Hover** | `danger-hover` | `#F87171` (Bright Red) | Error hover states |
| **Warning** | `warning` | `#F59E0B` (Warm Amber) | Warnings, cautions, attention |
| **Success** | `success` | `#10B981` (Fresh Green) | Success messages, positive feedback |
| **Info** | `info` | `#3B82F6` (Clear Blue) | Informational messages, tips |

### Light Mode Palette (Optional Toggle)

| Role | Token | Color | Usage |
|------|-------|-------|-------|
| **Background Primary** | `bg-primary` | `#FFFFFF` (Pure White) | Main app background |
| **Background Secondary** | `bg-secondary` | `#F8FAFC` (Soft Porcelain) | Cards, panels |
| **Background Tertiary** | `bg-tertiary` | `#F1F5F9` (Light Mist) | Hover states |
| **Accent Primary** | `accent-primary` | `#4F46E5` (Deep Indigo) | Primary actions |
| **Accent Secondary** | `accent-secondary` | `#0D9488` (Deep Teal) | Success states |
| **Text Primary** | `text-primary` | `#0F172A` (Deep Navy) | Primary text |
| **Text Secondary** | `text-secondary` | `#475569` (Slate Gray) | Secondary text |
| **Text Tertiary** | `text-tertiary` | `#94A3B8` (Soft Gray) | Placeholders |
| **Border Subtle** | `border-subtle` | `#E2E8F0` (Light Border) | Dividers, cards |
| **Border Emphasis** | `border-emphasis` | `#CBD5E1` (Medium Border) | Focus states |
| **Danger** | `danger` | `#DC2626` (Strong Red) | Errors, destructive |
| **Warning** | `warning` | `#D97706` (Deep Amber) | Warnings |
| **Success** | `success` | `#059669` (Deep Green) | Success states |

### Glassmorphism Colors (Overlays)

| Element | Background | Border | Blur |
|---------|------------|--------|------|
| **Navbar** | `rgba(11, 15, 25, 0.85)` | `rgba(255, 255, 255, 0.08)` | 16px |
| **Modal Overlay** | `rgba(11, 15, 25, 0.75)` | none | 8px |
| **Floating Elements** | `rgba(21, 27, 43, 0.90)` | `rgba(255, 255, 255, 0.10)` | 12px |
| **Dropdowns** | `rgba(21, 27, 43, 0.95)` | `rgba(255, 255, 255, 0.12)` | 12px |
| **Toasts** | `rgba(30, 41, 59, 0.95)` | `rgba(255, 255, 255, 0.08)` | 8px |

### Color Application Guidelines

- **60-30-10 Rule**: 60% neutral backgrounds, 30% secondary surfaces, 10% accent colors
- **Contrast Ratios**: Minimum 4.5:1 for text (WCAG AA), aim for 7:1 (WCAG AAA)
- **Accent Usage**: Use accent colors sparingly — only for primary actions and key status indicators
- **Status Colors**: Consistent semantic colors (success=teal/green, danger=red, warning=amber, info=blue)
- **Dark Mode First**: Design for dark mode primarily, ensure light mode maintains quality
- **Gradient Restraint**: Use gradients only for primary buttons and special highlights

---

## Typography

### Font Stack

```css
/* Primary Font */
font-family: 'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;

/* Fallback Chain */
font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;

/* Monospace (if needed for code/metadata) */
font-family: 'JetBrains Mono', 'Fira Code', 'SF Mono', Consolas, monospace;
```

### Variable Font Support

When available, use variable fonts for smooth weight transitions:

```css
@font-face {
  font-family: 'Inter';
  font-weight: 100 900;
  font-stretch: 75% 125%;
  font-display: swap;
  src: url('/fonts/Inter-Variable.woff2') format('woff2');
}
```

### Type Scale (Golden Ratio Inspired)

| Level | Size | Weight | Line Height | Letter Spacing | Usage |
|-------|------|--------|-------------|----------------|-------|
| **Display** | 56px (3.5rem) | 800 (ExtraBold) | 1.1 | -0.03em | Hero sections, marketing, empty state titles |
| **H1** | 40px (2.5rem) | 700 (Bold) | 1.15 | -0.02em | Page titles, modal headers |
| **H2** | 32px (2rem) | 600 (SemiBold) | 1.2 | -0.02em | Section headers, dashboard titles |
| **H3** | 24px (1.5rem) | 600 (SemiBold) | 1.3 | -0.01em | Card titles, subsection headers |
| **H4** | 20px (1.25rem) | 600 (SemiBold) | 1.4 | 0 | Subsection titles, group headers |
| **Body Large** | 18px (1.125rem) | 400 (Regular) | 1.6 | 0 | Lead paragraphs, important text, introductions |
| **Body** | 16px (1rem) | 400 (Regular) | 1.6 | 0 | Primary body text, descriptions, content |
| **Body Small** | 14px (0.875rem) | 400 (Regular) | 1.5 | 0 | Secondary text, captions, helper text |
| **Caption** | 12px (0.75rem) | 500 (Medium) | 1.4 | +0.01em | Labels, timestamps, metadata, badges |
| **Button** | 16px (1rem) | 600 (SemiBold) | 1 | +0.02em | Button text (sentence case preferred) |
| **Input** | 16px (1rem) | 400 (Regular) | 1.5 | 0 | Form input text |

### Typography Principles

- **Hierarchy**: Clear visual distinction through size, weight, and color (not just size alone)
- **Rhythm**: Consistent vertical spacing using 8px baseline grid
- **Contrast**: Primary text high contrast, secondary intentionally muted, tertiary subtle
- **Alignment**: Left-aligned for readability (RTL support if needed), center only for short display text
- **Line Length**: Maximum 65-75 characters per line for optimal readability
- **Letter Spacing**: Negative tracking for headings (-0.02em to -0.03em), normal for body, slight positive for caps
- **Paragraph Spacing**: 1.5x line-height between paragraphs (24px for body text)
- **Heading Spacing**: 1.5x font-size margin-bottom (H1: 60px, H2: 48px, H3: 36px)

### Typography Anti-Patterns (Avoid)

- ❌ Pure black (`#000000`) text on white — use `#0F172A` instead
- ❌ Pure white (`#FFFFFF`) text on dark — use `#F8FAFC` instead
- ❌ More than 3 font weights in a single view
- ❌ Center-aligned body text (hard to read)
- ❌ Line height less than 1.4 for body text
- ❌ Font size smaller than 12px (accessibility)
- ❌ More than 2 typefaces in the application

---

## Spacing & Layout

### Spacing Scale (8px Base with Golden Ratio)

```css
/* Spacing Tokens */
--space-0: 0px;
--space-1: 4px;    /* 0.25rem - Micro spacing */
--space-2: 8px;    /* 0.5rem - Tight spacing */
--space-3: 12px;   /* 0.75rem - Close spacing */
--space-4: 16px;   /* 1rem - Base spacing */
--space-5: 20px;   /* 1.25rem - Comfortable spacing */
--space-6: 24px;   /* 1.5rem - Standard gap */
--space-8: 32px;   /* 2rem - Section spacing */
--space-10: 40px;  /* 2.5rem - Large gap */
--space-12: 48px;  /* 3rem - XL gap */
--space-16: 64px;  /* 4rem - Hero spacing */
--space-20: 80px;  /* 5rem - Feature spacing */
--space-24: 96px;  /* 6rem - Major section */
--space-32: 128px; /* 8rem - Epic spacing */
```

### Layout Principles

- **Generous Whitespace**: Use `space-6`, `space-8`, `space-12` liberally to create breathing room and premium feel
- **Card Padding**: Minimum `space-6` (24px) padding inside cards for comfortable content density
- **Section Spacing**: `space-16` (64px) to `space-24` (96px) between major sections
- **Component Spacing**: `space-2` to `space-3` between related elements, `space-6` between unrelated groups
- **Page Margins**: Responsive — `space-4` (mobile), `space-6` (tablet), `space-8` to `space-10` (desktop)
- **Vertical Rhythm**: Maintain consistent 8px baseline grid throughout
- **Asymmetric Balance**: Use creative asymmetry where it enhances visual interest (offset grids, varied card heights)

### Grid System

| Breakpoint | Columns | Gutter | Margin | Max Width |
|------------|---------|--------|--------|-----------|
| **Mobile** (375-640px) | 4 | 16px | 16px | 100% |
| **Tablet** (641-1024px) | 8 | 24px | 24px | 100% |
| **Desktop Small** (1025-1280px) | 12 | 24px | 32px | 1200px |
| **Desktop** (1281-1536px) | 12 | 32px | 48px | 1400px |
| **Desktop Large** (1537px+) | 12 | 32px | 64px | 1600px |

### Container Widths

```css
/* Container Max Widths */
--container-sm: 640px;   /* Small content, forms */
--container-md: 768px;   /* Medium content */
--container-lg: 1024px;  /* Large content */
--container-xl: 1280px;  /* XL content */
--container-2xl: 1536px; /* Full width */
--container-prose: 65ch; /* Optimal reading width */
```

---

## Visual Effects

### Shadows (Depth System — Cinematic Quality)

```css
/* Shadow Tokens — Dark Mode Optimized */
--shadow-xs: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
--shadow-sm: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06);
--shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
--shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
--shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
--shadow-2xl: 0 25px 50px -12px rgba(0, 0, 0, 0.25);

/* Colored Shadows (for accent elements) */
--shadow-indigo: 0 4px 14px 0 rgba(99, 102, 241, 0.4);
--shadow-teal: 0 4px 14px 0 rgba(20, 184, 166, 0.4);
--shadow-red: 0 4px 14px 0 rgba(239, 68, 68, 0.4);

/* Inner Shadows (for depth) */
--shadow-inner: inset 0 2px 4px 0 rgba(0, 0, 0, 0.06);
--shadow-inner-strong: inset 0 2px 6px 0 rgba(0, 0, 0, 0.15);

/* Glow Effects */
--glow-indigo: 0 0 20px rgba(99, 102, 241, 0.5);
--glow-teal: 0 0 20px rgba(20, 184, 166, 0.5);
```

**Shadow Usage Guide**:

| Element | Rest Shadow | Hover Shadow | Transition |
|---------|-------------|--------------|------------|
| **Cards (default)** | `shadow-md` | `shadow-lg` + translateY(-2px) | 200ms ease-out |
| **Cards (elevated)** | `shadow-lg` | `shadow-xl` + translateY(-4px) | 200ms ease-out |
| **Buttons (primary)** | `shadow-md` | `shadow-lg` + translateY(-1px) | 150ms ease-out |
| **Buttons (hover)** | — | `shadow-indigo` (colored glow) | 150ms ease-out |
| **Dropdowns/Menus** | `shadow-xl` | — | — |
| **Modals** | `shadow-2xl` | — | — |
| **FAB (Floating)** | `shadow-lg` | `shadow-xl` + translateY(-2px) | 200ms ease-out |
| **Toasts** | `shadow-xl` | — | — |

### Glassmorphism (Subtle & Sophisticated)

**Recipe 1: Navbar (Sticky Header)**
```css
.navbar {
  background: rgba(11, 15, 25, 0.85);
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
```

**Recipe 2: Modal Overlay**
```css
.modal-overlay {
  background: rgba(11, 15, 25, 0.75);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}
```

**Recipe 3: Floating Elements (FAB, Dropdowns)**
```css
.floating-element {
  background: rgba(21, 27, 43, 0.95);
  backdrop-filter: blur(12px) saturate(180%);
  -webkit-backdrop-filter: blur(12px) saturate(180%);
  border: 1px solid rgba(255, 255, 255, 0.10);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}
```

**Recipe 4: Cards (Subtle Depth)**
```css
.card {
  background: rgba(21, 27, 43, 0.6);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255, 255, 255, 0.06);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}
```

**Glassmorphism Guidelines**:
- Use `saturate(180%)` to enhance colors visible through blur
- Border opacity: 0.06-0.12 for subtle definition
- Background opacity: 0.6-0.95 depending on elevation
- Blur radius: 8-16px for smooth effect
- Performance: Use sparingly on mobile devices

### Inner Glows (Soft Depth)

**Recipe: Input Fields (Focused State)**
```css
.input-focused {
  box-shadow: 
    0 0 0 2px rgba(99, 102, 241, 0.2),
    inset 0 1px 2px rgba(0, 0, 0, 0.1);
}
```

**Recipe: Card Highlight (Top Edge)**
```css
.card-highlight {
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);
}
```

**Recipe: Button Press (Active State)**
```css
.button-active {
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.2);
}
```

### Gradients (Minimal & Purposeful)

**Primary Button Gradient**
```css
.btn-primary {
  background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
}
.btn-primary:hover {
  background: linear-gradient(135deg, #818CF8 0%, #A78BFA 100%);
}
```

**Subtle Background Glow**
```css
.background-glow {
  background: radial-gradient(
    circle at center,
    rgba(99, 102, 241, 0.15) 0%,
    transparent 70%
  );
}
```

**Text Gradient (Special Headings)**
```css
.text-gradient {
  background: linear-gradient(135deg, #6366F1 0%, #14B8A6 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
```

**Gradient Guidelines**:
- Use only for primary CTAs and special highlights
- Angle: 135deg (top-left to bottom-right) for natural flow
- Contrast: Ensure gradient maintains readability
- Subtlety: Adjacent colors on color wheel for smooth transitions

### Border Radius (Consistent & Purposeful)

```css
/* Border Radius Tokens */
--radius-sm: 4px;    /* Buttons, small inputs, badges */
--radius-md: 8px;    /* Cards, standard inputs, dropdowns */
--radius-lg: 12px;   /* Large cards, modals, panels */
--radius-xl: 16px;   /* Feature cards, hero elements */
--radius-2xl: 24px;  /* Floating elements, FAB, large modals */
--radius-full: 9999px; /* Avatars, pills, toggles, chips */
```

**Border Radius Application**:

| Component | Radius | Notes |
|-----------|--------|-------|
| **Buttons** | 8px (md) | Consistent across sizes |
| **Inputs** | 8px (md) | Match buttons |
| **Cards** | 12px (lg) | Standard cards |
| **Large Cards** | 16px (xl) | Feature cards, dashboard widgets |
| **Modals** | 16px (xl) | Modal containers |
| **FAB** | 24px (2xl) | Floating action buttons |
| **Dropdowns** | 12px (lg) | Menu containers |
| **Toasts** | 12px (lg) | Notification containers |
| **Avatars** | full | Circular |
| **Pills/Chips** | full | Tags, filters |
| **Toggles** | full | Switch components |
| **Badges** | 4px (sm) | Small status indicators |

---

## Animations & Micro-interactions

### Timing Functions (Framer Motion Presets)

```typescript
// Framer Motion Transition Presets
const transitions = {
  // Standard easing (most UI animations)
  easeOut: [0.33, 1, 0.68, 1],
  
  // Bidirectional transitions (modals, drawers)
  easeInOut: [0.65, 0, 0.35, 1],
  
  // Playful, bouncy effects (success states, celebrations)
  spring: {
    type: 'spring',
    stiffness: 400,
    damping: 30,
    mass: 1,
  },
  
  // Smooth, gentle (fade, opacity)
  gentle: [0.25, 0.1, 0.25, 1],
  
  // Quick, snappy (toggles, checkboxes)
  snappy: [0.4, 0, 0.2, 1],
};
```

### Duration Scale

| Duration | Value | Usage |
|----------|-------|-------|
| **Instant** | 0ms | State changes, color swaps |
| **Fast** | 150ms | Small state changes, hover effects, icon transitions |
| **Normal** | 300ms | Most transitions, modals, dropdowns, cards |
| **Slow** | 500ms | Page transitions, complex animations, hero reveals |
| **Very Slow** | 800ms | Full page reveals, onboarding sequences |

### Essential Animations (Framer Motion Variants)

#### Fade In Up (Page/Content Load — Signature Animation)
```typescript
const fadeInUp = {
  hidden: { opacity: 0, y: 24 },
  visible: { 
    opacity: 1, 
    y: 0,
    transition: { duration: 0.5, ease: [0.33, 1, 0.68, 1] }
  }
};

// Usage with stagger
const containerVariants = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.1,
      delayChildren: 0.2
    }
  }
};
```

#### Slide Up (Modal/Drawer Enter)
```typescript
const slideUp = {
  hidden: { opacity: 0, y: 48, scale: 0.98 },
  visible: { 
    opacity: 1, 
    y: 0, 
    scale: 1,
    transition: { duration: 0.4, ease: [0.65, 0, 0.35, 1] }
  },
  exit: { 
    opacity: 0, 
    y: 48, 
    scale: 0.98,
    transition: { duration: 0.2 }
  }
};
```

#### Scale In (Tooltip/Popover/Dropdown)
```typescript
const scaleIn = {
  hidden: { opacity: 0, scale: 0.95 },
  visible: { 
    opacity: 1, 
    scale: 1,
    transition: { duration: 0.2, ease: [0.4, 0, 0.2, 1] }
  },
  exit: { 
    opacity: 0, 
    scale: 0.95,
    transition: { duration: 0.15 }
  }
};
```

#### Checkmark Draw (Task Complete — Satisfying)
```typescript
const checkmarkDraw = {
  hidden: { pathLength: 0, opacity: 0 },
  visible: { 
    pathLength: 1, 
    opacity: 1,
    transition: { 
      duration: 0.4, 
      ease: [0.65, 0, 0.35, 1]
    }
  }
};

// Apply to SVG path with strokeDasharray
```

#### Hover Lift (Cards — Premium Feel)
```typescript
const hoverLift = {
  rest: { 
    y: 0, 
    boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)' 
  },
  hover: { 
    y: -4, 
    boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.1)',
    transition: { duration: 0.2, ease: [0.4, 0, 0.2, 1] }
  }
};
```

#### Button Press (Tactile Feedback)
```typescript
const buttonPress = {
  rest: { scale: 1 },
  hover: { scale: 1.02 },
  tap: { scale: 0.98 },
};
```

#### Shimmer (Loading Skeleton)
```typescript
const shimmer = {
  animate: {
    backgroundPosition: ['200% 0', '-200% 0'],
    transition: {
      duration: 1.5,
      repeat: Infinity,
      ease: 'linear'
    }
  }
};

// Apply to skeleton with gradient background
```

### Stagger Animation Pattern (Load Sequences)

```typescript
// Stagger children with delay
const staggerContainer = {
  hidden: { opacity: 0 },
  visible: {
    opacity: 1,
    transition: {
      staggerChildren: 0.08,
      delayChildren: 0.1
    }
  }
};

const staggerItem = {
  hidden: { opacity: 0, y: 16 },
  visible: {
    opacity: 1,
    y: 0,
    transition: { duration: 0.4, ease: [0.33, 1, 0.68, 1] }
  }
};

// Usage: Wrap task list, cards, menu items
```

### Micro-interaction Guidelines

| Interaction | Animation | Duration | Easing |
|-------------|-----------|----------|--------|
| **Button Hover** | Scale 1.02 + shadow lift | 150ms | ease-out |
| **Button Press** | Scale 0.98 | 100ms | snappy |
| **Card Hover** | Lift -4px + shadow | 200ms | ease-out |
| **Toggle Switch** | Slide + spring | 200ms | spring |
| **Checkbox** | Scale in + checkmark draw | 200ms | ease-out |
| **Loading Skeleton** | Shimmer loop | 1.5s | linear |
| **Success Feedback** | Checkmark + scale | 400ms | ease-out |
| **Error Shake** | Subtle shake | 300ms | ease-in-out |
| **Toast Enter** | Slide from top + fade | 300ms | ease-out |
| **Toast Exit** | Fade + slide down | 200ms | ease-in |
| **Modal Enter** | Slide up + scale | 400ms | ease-out |
| **Modal Exit** | Reverse | 200ms | ease-in |
| **Dropdown Open** | Scale in + fade | 200ms | ease-out |
| **Page Transition** | Cross-fade | 300ms | ease-in-out |

---

## Component Style Guidelines

### Buttons (Primary Interaction Points)

**Primary Button**
```css
.btn-primary {
  /* Layout */
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px 24px;
  min-height: 48px;
  
  /* Typography */
  font-size: 16px;
  font-weight: 600;
  line-height: 1;
  letter-spacing: 0.02em;
  
  /* Colors */
  background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
  color: #FFFFFF;
  
  /* Border */
  border: none;
  border-radius: 8px;
  
  /* Shadow */
  box-shadow: 0 4px 6px rgba(99, 102, 241, 0.3);
  
  /* Transition */
  transition: all 0.2s ease-out;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 16px rgba(99, 102, 241, 0.4);
}

.btn-primary:active {
  transform: translateY(0) scale(0.98);
  box-shadow: 0 2px 4px rgba(99, 102, 241, 0.3);
}
```

**Secondary Button**
```css
.btn-secondary {
  background: transparent;
  color: #6366F1;
  border: 2px solid #6366F1;
  box-shadow: none;
}

.btn-secondary:hover {
  background: rgba(99, 102, 241, 0.1);
  transform: translateY(-1px);
}
```

**Tertiary Button (Text-only)**
```css
.btn-tertiary {
  background: transparent;
  color: #94A3B8;
  border: none;
  padding: 8px 16px;
}

.btn-tertiary:hover {
  color: #F8FAFC;
  background: rgba(255, 255, 255, 0.05);
}
```

**Button Sizes**

| Size | Height | Padding | Font Size |
|------|--------|---------|-----------|
| **Small** | 36px | 8px 16px | 14px |
| **Medium** | 48px | 12px 24px | 16px |
| **Large** | 56px | 16px 32px | 18px |

### Input Fields (Clean & Focused)

**Default State**
```css
.input {
  /* Layout */
  width: 100%;
  min-height: 48px;
  padding: 12px 16px;
  
  /* Typography */
  font-size: 16px;
  color: #F8FAFC;
  
  /* Background */
  background: #151B2B;
  
  /* Border */
  border: 1px solid #334155;
  border-radius: 8px;
  
  /* Transition */
  transition: all 0.2s ease-out;
}

.input::placeholder {
  color: #64748B;
}
```

**Focus State**
```css
.input:focus {
  outline: none;
  border-color: #6366F1;
  box-shadow: 
    0 0 0 3px rgba(99, 102, 241, 0.15),
    inset 0 1px 2px rgba(0, 0, 0, 0.1);
}
```

**Error State**
```css
.input-error {
  border-color: #EF4444;
  box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.15);
}

.error-message {
  color: #EF4444;
  font-size: 14px;
  margin-top: 6px;
  display: flex;
  align-items: center;
  gap: 6px;
}
```

**Floating Label**
```css
.input-group {
  position: relative;
}

.input-label {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #64748B;
  font-size: 16px;
  transition: all 0.2s ease-out;
  pointer-events: none;
}

.input:focus + .input-label,
.input:not(:placeholder-shown) + .input-label {
  top: 0;
  transform: translateY(-50%) scale(0.85);
  color: #6366F1;
  background: #151B2B;
  padding: 0 8px;
}
```

### Cards (Content Containers)

**Standard Card**
```css
.card {
  /* Layout */
  padding: 24px;
  
  /* Background */
  background: rgba(21, 27, 43, 0.6);
  backdrop-filter: blur(8px);
  
  /* Border */
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: 12px;
  
  /* Shadow */
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  
  /* Transition */
  transition: all 0.2s ease-out;
}

.card:hover {
  border-color: rgba(99, 102, 241, 0.3);
  box-shadow: 0 10px 15px rgba(0, 0, 0, 0.15);
}
```

**Interactive Card (Clickable)**
```css
.card-interactive {
  cursor: pointer;
}

.card-interactive:hover {
  transform: translateY(-4px);
  border-color: rgba(99, 102, 241, 0.5);
  box-shadow: 0 20px 25px rgba(0, 0, 0, 0.2);
}
```

### Task Card (Signature Component)

```css
.task-card {
  /* Layout */
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding: 20px 24px;
  
  /* Background & Border */
  background: rgba(21, 27, 43, 0.6);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: 12px;
  
  /* Shadow */
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  
  /* Transition */
  transition: all 0.2s ease-out;
}

.task-card:hover {
  background: rgba(21, 27, 43, 0.8);
  border-color: rgba(99, 102, 241, 0.3);
  box-shadow: 0 10px 15px rgba(0, 0, 0, 0.15);
}

.task-checkbox {
  /* Custom checkbox design */
  width: 24px;
  height: 24px;
  border: 2px solid #475569;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s ease-out;
  flex-shrink: 0;
}

.task-checkbox:checked {
  background: #14B8A6;
  border-color: #14B8A6;
}

.task-content {
  flex: 1;
  min-width: 0; /* Allow text truncation */
}

.task-title {
  font-size: 16px;
  font-weight: 500;
  color: #F8FAFC;
  margin-bottom: 4px;
}

.task-card.completed .task-title {
  text-decoration: line-through;
  color: #64748B;
}

.task-description {
  font-size: 14px;
  color: #94A3B8;
  line-height: 1.5;
}

.task-meta {
  display: flex;
  gap: 12px;
  margin-top: 12px;
}

.task-due-date {
  font-size: 12px;
  color: #64748B;
  display: flex;
  align-items: center;
  gap: 4px;
}

.priority-badge {
  font-size: 12px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 9999px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.priority-high {
  background: rgba(239, 68, 68, 0.15);
  color: #EF4444;
}

.priority-medium {
  background: rgba(245, 158, 11, 0.15);
  color: #F59E0B;
}

.priority-low {
  background: rgba(20, 184, 166, 0.15);
  color: #14B8A6;
}
```

### Modals (Focused Dialogs)

**Modal Overlay**
```css
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(11, 15, 25, 0.75);
  backdrop-filter: blur(8px);
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}
```

**Modal Container**
```css
.modal {
  /* Layout */
  width: 100%;
  max-width: 560px;
  max-height: 90vh;
  overflow: auto;
  
  /* Background */
  background: #151B2B;
  backdrop-filter: blur(12px);
  
  /* Border */
  border: 1px solid rgba(255, 255, 255, 0.10);
  border-radius: 16px;
  
  /* Shadow */
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 24px 32px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}

.modal-title {
  font-size: 24px;
  font-weight: 600;
  color: #F8FAFC;
}

.modal-close {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #94A3B8;
  transition: all 0.2s ease-out;
}

.modal-close:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #F8FAFC;
}

.modal-content {
  padding: 32px;
}

.modal-footer {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  padding: 24px 32px;
  border-top: 1px solid rgba(255, 255, 255, 0.06);
}
```

### Toast Notifications (Feedback Messages)

```css
.toast {
  /* Layout */
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 20px;
  min-width: 320px;
  max-width: 480px;
  
  /* Background */
  background: rgba(30, 41, 59, 0.95);
  backdrop-filter: blur(8px);
  
  /* Border */
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  
  /* Shadow */
  box-shadow: 0 20px 25px rgba(0, 0, 0, 0.2);
  
  /* Animation */
  animation: slideInFromRight 0.3s ease-out;
}

.toast-success {
  border-left: 4px solid #10B981;
}

.toast-error {
  border-left: 4px solid #EF4444;
}

.toast-warning {
  border-left: 4px solid #F59E0B;
}

.toast-info {
  border-left: 4px solid #3B82F6;
}

.toast-icon {
  flex-shrink: 0;
  width: 20px;
  height: 20px;
}

.toast-message {
  flex: 1;
  font-size: 14px;
  color: #F8FAFC;
}

.toast-close {
  flex-shrink: 0;
  color: #94A3B8;
  transition: color 0.2s;
}

.toast-close:hover {
  color: #F8FAFC;
}

@keyframes slideInFromRight {
  from {
    opacity: 0;
    transform: translateX(100%);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
```

### Navigation Bar (Sticky Header)

```css
.navbar {
  /* Layout */
  position: sticky;
  top: 0;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  z-index: 100;
  
  /* Glassmorphism */
  background: rgba(11, 15, 25, 0.85);
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  
  /* Border */
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.navbar-logo {
  height: 40px;
  width: auto;
}

.navbar-links {
  display: flex;
  align-items: center;
  gap: 32px;
}

.navbar-link {
  font-size: 15px;
  font-weight: 500;
  color: #94A3B8;
  text-decoration: none;
  transition: color 0.2s ease-out;
  position: relative;
}

.navbar-link:hover,
.navbar-link.active {
  color: #F8FAFC;
}

.navbar-link.active::after {
  content: '';
  position: absolute;
  bottom: -20px;
  left: 0;
  right: 0;
  height: 2px;
  background: #6366F1;
  border-radius: 2px;
}

.navbar-user-menu {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 2px solid #6366F1;
  cursor: pointer;
  transition: all 0.2s ease-out;
}

.navbar-user-menu:hover {
  border-color: #818CF8;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
}
```

### Empty State (Beautiful & Motivating)

```css
.empty-state {
  /* Layout */
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 96px 24px;
  text-align: center;
  
  /* Background */
  background: radial-gradient(
    circle at center,
    rgba(99, 102, 241, 0.1) 0%,
    transparent 70%
  );
}

.empty-state-icon {
  width: 120px;
  height: 120px;
  margin-bottom: 32px;
  opacity: 0.5;
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-16px); }
}

.empty-state-title {
  font-size: 32px;
  font-weight: 700;
  color: #F8FAFC;
  margin-bottom: 12px;
}

.empty-state-description {
  font-size: 16px;
  color: #94A3B8;
  max-width: 400px;
  margin-bottom: 32px;
  line-height: 1.6;
}
```

---

## Design Inspirations

### Linear.app
**What to Emulate**:
- Clean depth through subtle shadows
- Perfect spacing rhythm
- Sophisticated dark mode
- Smooth, purposeful animations

**Key Takeaway**: Restraint creates elegance — every element has purpose

### Stripe.com
**What to Emulate**:
- Trustworthy professionalism
- Subtle, sophisticated gradients
- Exceptional attention to detail
- Clear visual hierarchy

**Key Takeaway**: Polish matters — pixel-perfect execution builds trust

### Apple.com
**What to Emulate**:
- Typography excellence
- Generous, confident whitespace
- Smooth scroll animations
- Premium product feel

**Key Takeaway**: Confidence in simplicity — let content breathe

### Notion.so
**What to Emulate**:
- Spacious, calm layouts
- Focus on content over chrome
- Approachable minimalism
- Warm, inviting aesthetic

**Key Takeaway**: Minimalism with warmth — approachable, not sterile

### Vercel.com
**What to Emulate**:
- Modern geometric aesthetics
- Subtle grid patterns
- Clean monochrome with accent pops
- Technical elegance

**Key Takeaway**: Technical products can feel premium and approachable

### Raycast.com
**What to Emulate**:
- Keyboard-first design thinking
- Compact, efficient layouts
- Smooth micro-interactions
- Developer-focused polish

**Key Takeaway**: Power users deserve beautiful tools

---

## Responsive Design

### Breakpoint System

```css
/* Tailwind-compatible breakpoints */
--breakpoint-sm: 640px;   /* Mobile landscape */
--breakpoint-md: 768px;   /* Tablet */
--breakpoint-lg: 1024px;  /* Desktop small */
--breakpoint-xl: 1280px;  /* Desktop */
--breakpoint-2xl: 1536px; /* Desktop large */
```

### Responsive Patterns

**Mobile First Approach**:
```css
/* Base styles (mobile) */
.card {
  padding: 16px;
  margin: 16px;
}

/* Tablet */
@media (min-width: 768px) {
  .card {
    padding: 24px;
    margin: 24px;
  }
}

/* Desktop */
@media (min-width: 1024px) {
  .card {
    padding: 32px;
    margin: 32px;
  }
}
```

**Grid Adaptation**:
```css
/* Mobile: Single column */
.task-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

/* Tablet: Two columns */
@media (min-width: 768px) {
  .task-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
  }
}

/* Desktop: Three columns */
@media (min-width: 1024px) {
  .task-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 32px;
  }
}
```

### Mobile-First Principles

- **Touch Targets**: Minimum 44x44px for all interactive elements
- **Thumb Zone**: Primary actions in comfortable thumb reach (bottom-right for right-handed)
- **No Horizontal Scroll**: Content fits within viewport width
- **Readable Text**: Minimum 16px without zoom
- **Adequate Spacing**: 8px+ between interactive elements
- **Stacked Layout**: Vertical stacking on mobile, grids on desktop
- **Simplified Navigation**: Hamburger menu or bottom nav on mobile
- **Optimized Images**: Responsive images with appropriate sizes

---

## Accessibility Requirements

### WCAG 2.1 AA Compliance

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| **Color Contrast** | 4.5:1 normal, 3:1 large | All text meets minimum |
| **Focus Indicators** | Visible, 3px minimum | 2px indigo outline + offset |
| **Keyboard Navigation** | Full functionality | Tab order, skip links |
| **Screen Reader Support** | Semantic HTML | ARIA labels, roles |
| **Motion** | Respect preferences | `prefers-reduced-motion` |
| **Touch Targets** | 44x44px minimum | All buttons, inputs |

### Focus States

```css
/* Default focus ring */
*:focus {
  outline: 2px solid #6366F1;
  outline-offset: 2px;
}

/* Focus within (composite components) */
.composite-component:focus-within {
  box-shadow: 0 0 0 2px #6366F1;
}

/* Remove default, add custom */
button:focus,
input:focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.4);
}
```

### Screen Reader Considerations

- Use semantic HTML elements (`<button>`, `<nav>`, `<main>`, `<article>`)
- Add `aria-label` to icon-only buttons
- Use `aria-live` for dynamic content (toasts, loading states)
- Provide `aria-expanded` for collapsible sections
- Use `role="dialog"` and `aria-modal="true"` for modals
- Add `aria-describedby` for form field help text

### Reduced Motion

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## Dark Mode Guidelines

### Default Theme (Dark Mode First)

Dark mode is the **default and primary** design target:

- **Deep, Rich Backgrounds**: Never pure black (`#000000`), use deep navy (`#0B0F19`)
- **Soft, Muted Text**: Never pure white (`#FFFFFF`), use off-white (`#F8FAFC`)
- **Desaturated Accents**: Slightly desaturated for reduced eye strain
- **Subtle Depth**: Shadows and layering create dimension
- **Warm Undertones**: Avoid cold, clinical feel

### Light Mode Adaptation

When implementing light mode:

- Maintain same accent colors (slightly adjusted for contrast)
- Preserve all spacing and typography
- Ensure shadows are subtle (easier on light backgrounds)
- Test thoroughly for contrast compliance
- Avoid pure white backgrounds (use `#F8FAFC`)

### Theme Switching

```css
/* Smooth transition */
html {
  transition: background-color 0.3s ease, color 0.3s ease;
}

/* Persist preference */
@media (prefers-color-scheme: dark) {
  html:not(.light-mode) {
    /* Dark mode styles */
  }
}

html.light-mode {
  /* Light mode styles */
}
```

---

## Performance Considerations

### Animation Performance

**GPU-Accelerated Properties** (Use these):
- `transform` (translate, scale, rotate)
- `opacity`
- `filter` (blur, brightness)

**Avoid Animating** (CPU-intensive):
- `width`, `height`
- `top`, `left`, `right`, `bottom`
- `margin`, `padding`
- `font-size`

**Optimization Techniques**:
```css
/* Use will-change sparingly */
.animated-element {
  will-change: transform, opacity;
}

/* Remove will-change after animation */
.animated-element.done {
  will-change: auto;
}

/* Use contain for complex components */
.complex-component {
  contain: layout style paint;
}
```

### Loading States

**Skeleton Screens**:
- Match content layout exactly
- Subtle shimmer animation (1.5s loop)
- Use same spacing as final content
- Fade smoothly to loaded content

**Progress Indicators**:
- Elegant, not distracting
- Use for operations > 1 second
- Show progress percentage when possible

**Lazy Loading**:
- Smooth fade-in as content loads
- Placeholder aspect ratios
- Prioritize above-fold content

### Image/Icon Optimization

- **SVG for Icons**: Crisp at all sizes, small file size
- **Icon Library**: Lucide React (consistent stroke weight)
- **Compress Raster Images**: WebP format, appropriate quality
- **Lazy Load**: Off-screen images, below-fold content
- **Responsive Images**: `srcset` for different resolutions
- **Icon Size**: 20x20px standard, 24px for emphasis

---

## Quality Checklist

Before considering UI complete, verify all items:

### Visual Quality
- [ ] All animations run at 60 FPS on target devices
- [ ] Color contrast meets WCAG AA standards (4.5:1 minimum)
- [ ] All interactive elements have clear hover/active states
- [ ] Typography hierarchy is consistent throughout
- [ ] Spacing follows 8px grid system
- [ ] Dark mode is polished and default
- [ ] Light mode maintains quality and contrast

### Interaction Quality
- [ ] Keyboard navigation works flawlessly
- [ ] Mobile touch targets are 44x44px minimum
- [ ] Loading states exist for all async operations
- [ ] Error states are clear and helpful
- [ ] Empty states are elegant and encouraging
- [ ] Micro-interactions feel polished and intentional
- [ ] Focus indicators are visible and clear

### Responsive Quality
- [ ] Responsive breakpoints work smoothly
- [ ] Mobile stacking is logical and usable
- [ ] Desktop grids are balanced and spacious
- [ ] No horizontal scrolling at any breakpoint
- [ ] Text is readable without zoom at all sizes

### Accessibility Quality
- [ ] Screen reader support is complete
- [ ] `prefers-reduced-motion` is respected
- [ ] All images have alt text
- [ ] Form labels are associated correctly
- [ ] Skip links are functional

### Performance Quality
- [ ] Lighthouse performance score > 90
- [ ] First Contentful Paint < 1.5s
- [ ] Time to Interactive < 3.5s
- [ ] Cumulative Layout Shift < 0.1
- [ ] No layout thrashing during animations

---

## Implementation Notes

### Tailwind CSS Configuration

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: '#0B0F19',
        secondary: '#151B2B',
        tertiary: '#1F2937',
        indigo: {
          DEFAULT: '#6366F1',
          hover: '#818CF8',
        },
        teal: {
          DEFAULT: '#14B8A6',
          hover: '#2DD4BF',
        },
      },
      fontFamily: {
        sans: ['Inter', 'SF Pro Display', 'system-ui', 'sans-serif'],
      },
      boxShadow: {
        'indigo': '0 4px 14px 0 rgba(99, 102, 241, 0.4)',
        'teal': '0 4px 14px 0 rgba(20, 184, 166, 0.4)',
      },
      animation: {
        'fade-in-up': 'fadeInUp 0.5s ease-out',
        'slide-up': 'slideUp 0.4s ease-out',
        'scale-in': 'scaleIn 0.2s ease-out',
        'shimmer': 'shimmer 1.5s linear infinite',
      },
      keyframes: {
        fadeInUp: {
          '0%': { opacity: '0', transform: 'translateY(24px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        // ... more keyframes
      },
    },
  },
}
```

### Framer Motion Configuration

```typescript
// framer-motion.config.ts
export const transitions = {
  easeOut: [0.33, 1, 0.68, 1],
  easeInOut: [0.65, 0, 0.35, 1],
  spring: {
    type: 'spring',
    stiffness: 400,
    damping: 30,
    mass: 1,
  },
};

export const durations = {
  fast: 0.15,
  normal: 0.3,
  slow: 0.5,
};

export const variants = {
  fadeInUp: {
    hidden: { opacity: 0, y: 24 },
    visible: { opacity: 1, y: 0 },
  },
  // ... more variants
};
```

---

**Last Updated**: 2026-02-19  
**Feature Branch**: `003-premium-ui-todo`  
**Status**: Draft — Ready for Implementation
