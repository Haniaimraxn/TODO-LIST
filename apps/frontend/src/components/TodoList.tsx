import { useState, useEffect } from 'react';
import apiClient from '../lib/api';

interface Todo {
  id: string;
  title: string;
  description?: string;
  status: string;
  priority: string;
  due_date?: string;
  created_at: string;
  updated_at: string;
  owner_id: string;
}

const TodoList = () => {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchTodos = async () => {
      try {
        const response = await apiClient.getInstance().get('/api/tasks/');
        setTodos(response.data);
      } catch (err) {
        setError('Failed to fetch tasks');
        console.error('Error fetching tasks:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchTodos();
  }, []);

  const toggleTodoCompletion = async (todoId: string) => {
    try {
      const response = await apiClient.getInstance().patch(`/api/tasks/${todoId}/complete`);
      // Update the todo in the local state
      setTodos(todos.map(todo =>
        todo.id === todoId ? { ...todo, status: response.data.status } : todo
      ));
    } catch (err) {
      console.error('Error toggling task completion:', err);
    }
  };

  const deleteTodo = async (todoId: string) => {
    try {
      await apiClient.getInstance().delete(`/api/tasks/${todoId}`);
      // Remove the todo from the local state
      setTodos(todos.filter(todo => todo.id !== todoId));
    } catch (err) {
      console.error('Error deleting task:', err);
    }
  };

  if (loading) {
    return (
      <div className="text-center py-8">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600 mx-auto"></div>
        <p className="text-gray-600 mt-2">Loading tasks...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-8">
        <div className="text-red-500 bg-red-50 p-4 rounded-lg">
          <svg className="w-6 h-6 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          <p className="font-medium">{error}</p>
        </div>
      </div>
    );
  }

  if (todos.length === 0) {
    return (
      <div className="text-center py-12 bg-gray-50 rounded-lg">
        <svg className="w-16 h-16 mx-auto text-gray-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
        </svg>
        <p className="text-gray-500 text-lg">No tasks yet</p>
        <p className="text-gray-400 text-sm mt-1">Click "Add Task" to create your first task</p>
      </div>
    );
  }

  return (
    <div className="bg-white shadow overflow-hidden sm:rounded-lg">
      <ul className="divide-y divide-gray-200">
        {todos.map((todo) => (
          <li key={todo.id} className="hover:bg-gray-50 transition-colors">
            <div className="px-4 py-4 sm:px-6">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <button
                    onClick={() => toggleTodoCompletion(todo.id)}
                    className={`flex-shrink-0 w-5 h-5 rounded border ${
                      todo.status === 'completed'
                        ? 'bg-green-500 border-green-500 text-white'
                        : 'border-gray-300 hover:border-indigo-500'
                    } flex items-center justify-center transition-colors`}
                    aria-label={todo.status === 'completed' ? 'Mark as incomplete' : 'Mark as complete'}
                  >
                    {todo.status === 'completed' && (
                      <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 20 20">
                        <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                      </svg>
                    )}
                  </button>
                  <p className={`text-sm font-medium truncate ${
                    todo.status === 'completed' ? 'text-gray-500 line-through' : 'text-indigo-600'
                  }`}>
                    {todo.title}
                  </p>
                </div>
                <div className="ml-2 flex-shrink-0 flex items-center space-x-2">
                  <span className={`px-2 py-1 text-xs font-semibold rounded-full ${
                    todo.status === 'completed'
                      ? 'bg-green-100 text-green-800'
                      : todo.status === 'in_progress'
                        ? 'bg-yellow-100 text-yellow-800'
                        : 'bg-blue-100 text-blue-800'
                  }`}>
                    {todo.status.replace('_', ' ')}
                  </span>
                  <span className={`px-2 py-1 text-xs font-semibold rounded-full ${
                    todo.priority === 'high'
                      ? 'bg-red-100 text-red-800'
                      : todo.priority === 'medium'
                        ? 'bg-yellow-100 text-yellow-800'
                        : 'bg-gray-100 text-gray-800'
                  }`}>
                    {todo.priority}
                  </span>
                </div>
              </div>
              <div className="mt-3 sm:flex sm:justify-between">
                <div className="sm:flex sm:flex-col">
                  {todo.description && (
                    <p className="text-sm text-gray-600 line-clamp-2">{todo.description}</p>
                  )}
                  <div className="mt-2 flex items-center text-xs text-gray-500 space-x-4">
                    <p>
                      Created: {new Date(todo.created_at).toLocaleDateString()}
                    </p>
                    {todo.due_date && (
                      <p className={
                        new Date(todo.due_date) < new Date() && todo.status !== 'completed'
                          ? 'text-red-600 font-medium'
                          : ''
                      }>
                        Due: {new Date(todo.due_date).toLocaleDateString()}
                      </p>
                    )}
                  </div>
                </div>
              </div>
            </div>
            <div className="bg-gray-50 px-4 py-3 sm:px-6">
              <div className="flex flex-col sm:flex-row sm:justify-between gap-2">
                <button
                  onClick={() => toggleTodoCompletion(todo.id)}
                  className={`w-full sm:w-auto inline-flex justify-center items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white ${
                    todo.status === 'completed'
                      ? 'bg-yellow-600 hover:bg-yellow-700'
                      : 'bg-green-600 hover:bg-green-700'
                  } focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 transition-colors`}
                >
                  {todo.status === 'completed' ? 'Mark Incomplete' : 'Mark Complete'}
                </button>
                <button
                  onClick={() => deleteTodo(todo.id)}
                  className="w-full sm:w-auto inline-flex justify-center items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 transition-colors"
                >
                  Delete
                </button>
              </div>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default TodoList;