/**
 * Validates password strength based on requirements:
 * - At least 8 characters
 * - Mixed case (uppercase and lowercase)
 * - Contains numbers
 * 
 * @param password The password to validate
 * @returns An object with 'valid' boolean and 'errors' array
 */
export function validatePasswordStrength(password: string): { valid: boolean; errors: string[] } {
  const errors: string[] = [];

  if (password.length < 8) {
    errors.push("Password must be at least 8 characters long");
  }

  if (!/[a-z]/.test(password)) {
    errors.push("Password must contain at least one lowercase letter");
  }

  if (!/[A-Z]/.test(password)) {
    errors.push("Password must contain at least one uppercase letter");
  }

  if (!/\d/.test(password)) {
    errors.push("Password must contain at least one number");
  }

  return {
    valid: errors.length === 0,
    errors
  };
}

/**
 * Validates email format using a basic regex pattern
 * 
 * @param email The email to validate
 * @returns Boolean indicating if the email format is valid
 */
export function validateEmailFormat(email: string): boolean {
  const pattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
  return pattern.test(email);
}