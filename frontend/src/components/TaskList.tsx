import { Task } from '@/src/app/tasks/page';

interface TaskListProps {
  tasks: Task[];
  onToggleCompletion: (id: number, completed: boolean) => void;
  onDeleteTask: (id: number) => void;
}

export const TaskList = ({ tasks, onToggleCompletion, onDeleteTask }: TaskListProps) => {
  if (tasks.length === 0) {
    return (
      <div className="p-6 text-center">
        <h3 className="text-lg font-medium text-gray-900">No tasks yet</h3>
        <p className="mt-1 text-gray-500">Get started by creating a new task.</p>
      </div>
    );
  }

  return (
    <ul className="divide-y divide-gray-200">
      {tasks.map((task) => (
        <li key={task.id} className="p-4 hover:bg-gray-50">
          {/* Desktop layout */}
          <div className="hidden md:flex items-center justify-between">
            <div className="flex items-center min-w-0 flex-1">
              <input
                type="checkbox"
                checked={task.completed}
                onChange={(e) => onToggleCompletion(task.id, e.target.checked)}
                className="h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
              />
              <div className="ml-4 flex-1 min-w-0">
                <p className={`text-sm font-medium truncate ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                  {task.title}
                </p>
                {task.description && (
                  <p className={`text-sm truncate ${task.completed ? 'text-gray-400' : 'text-gray-500'}`}>
                    {task.description}
                  </p>
                )}
              </div>
            </div>
            <div className="ml-4 flex-shrink-0">
              <button
                onClick={() => onDeleteTask(task.id)}
                className="inline-flex items-center px-3 py-1 border border-transparent text-sm leading-5 font-medium rounded-md text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
              >
                Delete
              </button>
            </div>
          </div>

          {/* Mobile layout */}
          <div className="md:hidden flex flex-col">
            <div className="flex items-start">
              <input
                type="checkbox"
                checked={task.completed}
                onChange={(e) => onToggleCompletion(task.id, e.target.checked)}
                className="mt-1 h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
              />
              <div className="ml-3 flex-1 min-w-0">
                <p className={`text-sm font-medium ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                  {task.title}
                </p>
                {task.description && (
                  <p className={`text-sm mt-1 ${task.completed ? 'text-gray-400' : 'text-gray-500'}`}>
                    {task.description}
                  </p>
                )}
              </div>
            </div>
            <div className="mt-2 flex justify-end">
              <button
                onClick={() => onDeleteTask(task.id)}
                className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs leading-4 font-medium rounded text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
              >
                Delete
              </button>
            </div>
          </div>

          <div className="mt-2 flex flex-wrap items-center justify-between text-xs text-gray-500 gap-2">
            <span>Created: {new Date(task.created_at).toLocaleDateString()}</span>
            <span>Updated: {new Date(task.updated_at).toLocaleDateString()}</span>
          </div>
        </li>
      ))}
    </ul>
  );
};