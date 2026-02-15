import axios, { AxiosInstance } from 'axios';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8001',
    });

    // Request interceptor to add JWT token to requests
    this.client.interceptors.request.use(
      (config) => {
        // Retrieve JWT token from wherever it's stored (localStorage, cookie, etc.)
        // For Better Auth, the token might be stored with a different key
        const token = localStorage.getItem('better-auth.session_token') || 
                     localStorage.getItem('session_token') ||
                     localStorage.getItem('auth_token');

        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }

        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor to handle token expiration, etc.
    this.client.interceptors.response.use(
      (response) => {
        return response;
      },
      (error) => {
        if (error.response?.status === 401) {
          // Token might be expired or invalid, redirect to login
          localStorage.removeItem('better-auth.session_token');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  getInstance(): AxiosInstance {
    return this.client;
  }
}

export default new ApiClient();