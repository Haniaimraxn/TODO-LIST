import { validatePasswordStrength, validateEmailFormat } from '../utils/validation';

describe('Password Validation', () => {
  test('should return valid for strong password', () => {
    const result = validatePasswordStrength('ValidPass123');
    expect(result.valid).toBe(true);
    expect(result.errors).toHaveLength(0);
  });

  test('should return invalid for short password', () => {
    const result = validatePasswordStrength('Short1');
    expect(result.valid).toBe(false);
    expect(result.errors).toContain("Password must be at least 8 characters long");
  });

  test('should return invalid for password without uppercase', () => {
    const result = validatePasswordStrength('lowercase123');
    expect(result.valid).toBe(false);
    expect(result.errors).toContain("Password must contain at least one uppercase letter");
  });

  test('should return invalid for password without lowercase', () => {
    const result = validatePasswordStrength('UPPERCASE123');
    expect(result.valid).toBe(false);
    expect(result.errors).toContain("Password must contain at least one lowercase letter");
  });

  test('should return invalid for password without numbers', () => {
    const result = validatePasswordStrength('NoNumbers!');
    expect(result.valid).toBe(false);
    expect(result.errors).toContain("Password must contain at least one number");
  });
});

describe('Email Validation', () => {
  test('should return true for valid email', () => {
    const isValid = validateEmailFormat('test@example.com');
    expect(isValid).toBe(true);
  });

  test('should return false for invalid email', () => {
    const isValid = validateEmailFormat('invalid-email');
    expect(isValid).toBe(false);
  });

  test('should return false for email without domain', () => {
    const isValid = validateEmailFormat('test@');
    expect(isValid).toBe(false);
  });
});