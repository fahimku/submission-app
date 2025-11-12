import { useState } from 'react'
import './App.css'

function App() {
  const [formData, setFormData] = useState({
    name: '',
    age: ''
  })
  const [status, setStatus] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [submissions, setSubmissions] = useState([])
  const [showData, setShowData] = useState(false)
  const [isLoadingData, setIsLoadingData] = useState(false)

  // Update this URL to your PythonAnywhere API endpoint after deployment
  const API_URL = import.meta.env.VITE_API_URL || 'https://fahimku.pythonanywhere.com/api/submit' || 'http://localhost:5000/api/submit'
  const BASE_URL = API_URL.replace('/api/submit', '')

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setIsLoading(true)
    setStatus('')

    try {
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
      })

      const data = await response.json()

      if (response.ok) {
        setStatus('✅ Success! Data submitted successfully.')
        setFormData({ name: '', age: '' })
        // Refresh data if currently showing
        if (showData) {
          fetchSubmissions()
        }
      } else {
        setStatus(`❌ Error: ${data.error || 'Failed to submit data'}`)
      }
    } catch (error) {
      setStatus(`❌ Error: ${error.message}`)
    } finally {
      setIsLoading(false)
    }
  }

  const fetchSubmissions = async () => {
    setIsLoadingData(true)
    try {
      const response = await fetch(`${BASE_URL}/api/submissions`)
      const data = await response.json()

      if (response.ok) {
        setSubmissions(data.submissions || [])
        setShowData(true)
      } else {
        setStatus(`❌ Error: ${data.error || 'Failed to fetch data'}`)
      }
    } catch (error) {
      setStatus(`❌ Error: ${error.message}`)
    } finally {
      setIsLoadingData(false)
    }
  }

  const handleViewData = () => {
    if (showData) {
      setShowData(false)
    } else {
      fetchSubmissions()
    }
  }

  return (
    <div className="app-container">
      <div className="form-card">
        <h1>📝 User Submission Form</h1>
        <p className="subtitle">Submit your information below</p>
        
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="name">Name</label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              required
              placeholder="Enter your name"
              disabled={isLoading}
            />
          </div>

          <div className="form-group">
            <label htmlFor="age">Age</label>
            <input
              type="number"
              id="age"
              name="age"
              value={formData.age}
              onChange={handleChange}
              required
              min="1"
              max="150"
              placeholder="Enter your age"
              disabled={isLoading}
            />
          </div>

          <button type="submit" disabled={isLoading}>
            {isLoading ? 'Submitting...' : 'Submit'}
          </button>
        </form>

        {status && (
          <div className={`status-message ${status.includes('✅') ? 'success' : 'error'}`}>
            {status}
          </div>
        )}

        <button 
          type="button" 
          className="view-data-btn"
          onClick={handleViewData}
          disabled={isLoadingData}
        >
          {isLoadingData ? 'Loading...' : showData ? '📊 Hide Data' : '📊 View Data'}
        </button>

        {showData && (
          <div className="data-table-container">
            <h2>📋 All Submissions ({submissions.length})</h2>
            {submissions.length > 0 ? (
              <div className="table-wrapper">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>#</th>
                      <th>Name</th>
                      <th>Age</th>
                      <th>Timestamp</th>
                    </tr>
                  </thead>
                  <tbody>
                    {submissions.map((submission, index) => (
                      <tr key={index}>
                        <td>{index + 1}</td>
                        <td>{submission.Name}</td>
                        <td>{submission.Age}</td>
                        <td>{submission.Timestamp}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="no-data">No submissions yet. Be the first to submit!</p>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App

