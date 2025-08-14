import React, { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [tasks, setTasks] = useState([])
  const [agents, setAgents] = useState([])
  const [systemStatus, setSystemStatus] = useState('loading')

  useEffect(() => {
    // Mock data loading
    setTasks([
      { id: 'task-1', title: 'Sample Task 1', status: 'pending', priority: 'high' },
      { id: 'task-2', title: 'Sample Task 2', status: 'running', priority: 'medium' },
      { id: 'task-3', title: 'Sample Task 3', status: 'completed', priority: 'low' }
    ])

    setAgents([
      { id: 'agent-1', name: 'Task Processor', status: 'active', currentTask: 'task-2' },
      { id: 'agent-2', name: 'Data Analyzer', status: 'idle', currentTask: null }
    ])

    setSystemStatus('healthy')
  }, [])

  const getStatusColor = (status) => {
    switch (status) {
      case 'healthy':
      case 'active':
      case 'completed':
        return 'text-green-600'
      case 'running':
      case 'pending':
        return 'text-yellow-600'
      case 'failed':
      case 'error':
        return 'text-red-600'
      default:
        return 'text-gray-600'
    }
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-white shadow-lg">
        <div className="max-w-7xl mx-auto px-4">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-semibold text-gray-800">AI-Native System</h1>
            </div>
            <div className="flex items-center space-x-4">
              <span className={`px-3 py-1 rounded-full text-sm font-medium ${getStatusColor(systemStatus)}`}>
                System: {systemStatus}
              </span>
            </div>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Tasks Section */}
            <div className="bg-white overflow-hidden shadow rounded-lg">
              <div className="px-4 py-5 sm:p-6">
                <h3 className="text-lg leading-6 font-medium text-gray-900 mb-4">Tasks</h3>
                <div className="space-y-3">
                  {tasks.map((task) => (
                    <div key={task.id} className="border rounded-lg p-3">
                      <div className="flex justify-between items-start">
                        <div>
                          <h4 className="text-sm font-medium text-gray-900">{task.title}</h4>
                          <p className="text-sm text-gray-500">ID: {task.id}</p>
                        </div>
                        <div className="flex space-x-2">
                          <span className={`px-2 py-1 text-xs rounded-full ${getStatusColor(task.status)}`}>
                            {task.status}
                          </span>
                          <span className="px-2 py-1 text-xs rounded-full bg-blue-100 text-blue-800">
                            {task.priority}
                          </span>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>

            {/* Agents Section */}
            <div className="bg-white overflow-hidden shadow rounded-lg">
              <div className="px-4 py-5 sm:p-6">
                <h3 className="text-lg leading-6 font-medium text-gray-900 mb-4">Agents</h3>
                <div className="space-y-3">
                  {agents.map((agent) => (
                    <div key={agent.id} className="border rounded-lg p-3">
                      <div className="flex justify-between items-start">
                        <div>
                          <h4 className="text-sm font-medium text-gray-900">{agent.name}</h4>
                          <p className="text-sm text-gray-500">ID: {agent.id}</p>
                          {agent.currentTask && (
                            <p className="text-sm text-blue-600">Current: {agent.currentTask}</p>
                          )}
                        </div>
                        <span className={`px-2 py-1 text-xs rounded-full ${getStatusColor(agent.status)}`}>
                          {agent.status}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* System Metrics */}
          <div className="mt-6 bg-white overflow-hidden shadow rounded-lg">
            <div className="px-4 py-5 sm:p-6">
              <h3 className="text-lg leading-6 font-medium text-gray-900 mb-4">System Metrics</h3>
              <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                <div className="text-center">
                  <div className="text-2xl font-bold text-blue-600">{tasks.length}</div>
                  <div className="text-sm text-gray-500">Total Tasks</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-green-600">{agents.length}</div>
                  <div className="text-sm text-gray-500">Active Agents</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-yellow-600">
                    {tasks.filter(t => t.status === 'running').length}
                  </div>
                  <div className="text-sm text-gray-500">Running Tasks</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-purple-600">
                    {tasks.filter(t => t.status === 'completed').length}
                  </div>
                  <div className="text-sm text-gray-500">Completed Tasks</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

export default App
