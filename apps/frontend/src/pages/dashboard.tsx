import { useEffect, useState } from 'react';
import { getSession } from 'better-auth/client';
import { useRouter } from 'next/router';
import Head from 'next/head';
import TodoList from '../components/TodoList';
import TodoForm from '../components/TodoForm';

export default function DashboardPage() {
  const [user, setUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [showTodoForm, setShowTodoForm] = useState(false);
  const router = useRouter();

  useEffect(() => {
    const checkSession = async () => {
      try {
        const sessionData = await getSession();
        if (sessionData?.user) {
          setUser(sessionData.user);
        } else {
          // Redirect to login if not authenticated
          router.push('/login');
        }
      } catch (error) {
        console.error('Error checking session:', error);
        router.push('/login');
      } finally {
        setLoading(false);
      }
    };

    checkSession();
  }, [router]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Head>
        <title>Dashboard</title>
      </Head>
      <nav className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex">
              <div className="ml-6 flex items-center">
                <h1 className="text-xl font-semibold text-gray-900">Todo Dashboard</h1>
              </div>
            </div>
            <div className="ml-6 flex items-center">
              <span className="text-gray-700 mr-4">Welcome, {user ? (user.firstName || user.email || 'User') : 'User'}</span>
              <button
                onClick={async () => {
                  // Sign out and redirect to login
                  await fetch('/api/auth/sign-out', { method: 'POST' });
                  router.push('/login');
                }}
                className="ml-4 px-4 py-2 text-sm font-medium text-white bg-indigo-600 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
              >
                Sign out
              </button>
            </div>
          </div>
        </div>
      </nav>

      <main>
        <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="border-4 border-dashed border-gray-200 rounded-lg p-6">
              <div className="flex justify-between items-center mb-6">
                <h2 className="text-lg font-medium text-gray-900 mb-2">Your Dashboard</h2>
                <button
                  onClick={() => setShowTodoForm(!showTodoForm)}
                  className="px-4 py-2 text-sm font-medium text-white bg-indigo-600 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
                >
                  {showTodoForm ? 'Cancel' : 'Add Todo'}
                </button>
              </div>

              {showTodoForm && (
                <div className="mb-6">
                  <h3 className="text-md font-medium text-gray-900 mb-2">Create New Todo</h3>
                  <TodoForm onClose={() => setShowTodoForm(false)} />
                </div>
              )}

              <div className="mt-6">
                <h3 className="text-md font-medium text-gray-900 mb-4">Your Todos</h3>
                <TodoList />
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}