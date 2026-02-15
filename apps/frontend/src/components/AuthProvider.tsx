import React, { createContext, useContext, useEffect, useState } from 'react';

interface AuthContextType {
  user: any;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  register: (email: string, password: string, firstName: string, lastName: string) => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState(null);

  useEffect(() => {
    // Check if user is already logged in (e.g., from localStorage or cookie)
    // Implementation would depend on how the authentication state is persisted
  }, []);

  const login = async (email: string, password: string) => {
    // Implementation for login using Better Auth
    // This would typically involve calling the Better Auth API
  };

  const logout = () => {
    // Implementation for logout using Better Auth
    setUser(null);
  };

  const register = async (email: string, password: string, firstName: string, lastName: string) => {
    // Implementation for registration using Better Auth
  };

  const value = {
    user,
    login,
    logout,
    register
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};