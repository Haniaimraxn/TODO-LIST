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
        const response = await apiClient.getInstance().get('/api/todos/');
        setTodos(response.data);
      } catch (err) {
        setError('Failed to fetch todos');
        console.error('Error fetching todos:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchTodos();
  }, []);

  const toggleTodoCompletion = async (todoId: string) => {
    try {
      const response = await apiClient.getInstance().patch(`/api/todos/${todoId}/complete`);
      // Update the todo in the local state
      setTodos(todos.map(todo =>
        todo.id === todoId ? { ...todo, status: response.data.status } : todo
      ));
    } catch (err) {
      console.error('Error toggling todo completion:', err);
    }
  };

  const deleteTodo = async (todoId: string) => {
    try {
      await apiClient.getInstance().delete(`/api/todos/${todoId}`);
      // Remove the todo from the local state
      setTodos(todos.filter(todo => todo.id !== todoId));
    } catch (err) {
      console.error('Error deleting todo:', err);
    }
  };

  if (loading) {
    return <div className="text-center py-4">Loading todos...</div>;
  }

  if (error) {
    return <div className="text-center py-4 text-red-500">{error}</div>;
  }

  return (
    <div className="bg-white shadow overflow-hidden sm:rounded-md">
      <ul className="divide-y divide-gray-200">
        {todos.map((todo) => (
          <li key={todo.id}>
            <div className="px-4 py-4 sm:px-6">
              <div className="flex items-center justify-between">
                <p className="text-sm font-medium text-indigo-600 truncate">
                  {todo.title}
                </p>
                <div className="ml-2 flex-shrink-0 flex">
                  <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${
                    todo.status === 'completed'
                      ? 'bg-green-100 text-green-800'
                      : todo.status === 'in_progress'
                        ? 'bg-yellow-100 text-yellow-800'
                        : 'bg-blue-100 text-blue-800'
                  }`}>
                    {todo.status.replace('_', ' ')}
                  </span>
                </div>
              </div>
              <div className="mt-2 sm:flex sm:justify-between">
                <div className="sm:flex">
                  {todo.description && (
                    <p className="flex items-center text-sm text-gray-500">
                      {todo.description}
                    </p>
                  )}
                </div>
                <div className="mt-2 flex items-center text-sm text-gray-500 sm:mt-0">
                  <p>
                    Due: {todo.due_date ? new Date(todo.due_date).toLocaleDateString() : 'No due date'}
                  </p>
                </div>
              </div>
            </div>
            <div className="bg-gray-50 px-4 py-4 sm:px-6">
              <div className="flex justify-between">
                <button
                  onClick={() => toggleTodoCompletion(todo.id)}
                  className={`inline-flex items-center px-3 py-1 border border-transparent text-sm font-medium rounded-md shadow-sm text-white ${
                    todo.status === 'completed'
                      ? 'bg-yellow-600 hover:bg-yellow-700'
                      : 'bg-green-600 hover:bg-green-700'
                  }`}
                >
                  {todo.status === 'completed' ? 'Mark Incomplete' : 'Mark Complete'}
                </button>
                <button
                  onClick={() => deleteTodo(todo.id)}
                  className="inline-flex items-center px-3 py-1 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-red-600 hover:bg-red-700"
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