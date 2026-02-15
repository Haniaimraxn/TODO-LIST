# Data Model: JWT Authentication Integration for Todo Web App

## User Entity

**Entity Name**: User
**Description**: Represents an authenticated user in the system

### Fields
- `id` (UUID, Primary Key): Unique identifier for the user
- `email` (String, Unique, Required): User's email address used for authentication
- `password_hash` (String, Required): Hashed password for authentication
- `first_name` (String, Optional): User's first name
- `last_name` (String, Optional): User's last name
- `created_at` (DateTime, Required): Timestamp when the user account was created
- `updated_at` (DateTime, Required): Timestamp when the user account was last updated
- `is_active` (Boolean, Default: True): Flag indicating if the user account is active
- `email_verified` (Boolean, Default: False): Flag indicating if the user's email has been verified

## Todo Entity

**Entity Name**: Todo
**Description**: Represents a todo item owned by a user

### Fields
- `id` (UUID, Primary Key): Unique identifier for the todo item
- `title` (String, Required): Title of the todo item
- `description` (Text, Optional): Detailed description of the todo item
- `status` (Enum: 'pending', 'in_progress', 'completed', Default: 'pending'): Current status of the todo
- `priority` (Enum: 'low', 'medium', 'high', Default: 'medium'): Priority level of the todo
- `due_date` (DateTime, Optional): Date when the todo item is due
- `created_at` (DateTime, Required): Timestamp when the todo item was created
- `updated_at` (DateTime, Required): Timestamp when the todo item was last updated
- `owner_id` (UUID, Foreign Key to User.id, Required): Reference to the user who owns this todo

### Relationships
- `owner` (Many-to-One): Each todo belongs to one user (owner)
- `user.todos` (One-to-Many): Each user can have many todos

## Validation Rules

### User Validation
- Email must be a valid email format
- Email must be unique across all users
- Password must meet complexity requirements (minimum 8 characters with mixed case and numbers)
- First name and last name, if provided, must be between 1-50 characters

### Todo Validation
- Title must be between 1-200 characters
- Description, if provided, must be less than 10,000 characters
- Status must be one of the allowed enum values
- Priority must be one of the allowed enum values
- Due date, if provided, must be in the future
- Owner must be an existing user in the system

## State Transitions

### Todo Status Transitions
- `pending` → `in_progress`: When user starts working on the todo
- `in_progress` → `completed`: When user finishes the todo
- `completed` → `pending`: When user reopens the todo
- `in_progress` → `pending`: When user stops working on the todo

## Indexes

### User Indexes
- Index on `email` field for fast lookup during authentication
- Index on `created_at` for chronological queries

### Todo Indexes
- Index on `owner_id` for efficient retrieval of user's todos
- Index on `status` for filtering todos by status
- Index on `due_date` for sorting and filtering by deadline
- Composite index on (`owner_id`, `status`) for efficient user-specific status queries