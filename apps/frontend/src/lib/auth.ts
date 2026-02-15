// Better Auth client configuration
export const betterAuthClient = {
  baseURL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || "http://localhost:8001",
  // Configure JWT to be stored in httpOnly cookies with 15-30 min expiry
  cookieOptions: {
    // httpOnly: true, // This is typically handled on the server side
    maxAge: 1800, // 30 minutes in seconds (can be adjusted between 15-30 min)
    secure: process.env.NODE_ENV === 'production', // Use secure cookies in production
    sameSite: 'lax', // CSRF protection
  },
  // Additional configuration options can be added here
};