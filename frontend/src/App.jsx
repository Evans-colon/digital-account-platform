import React, { useState, useEffect } from 'react'
import { Wallet, ArrowRightLeft, PlusCircle, User, LogOut, Loader2, Mail, Lock, ShieldCheck } from 'lucide-react'
import { accountService, transactionService } from './services/services'

function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const [view, setView] = useState('login') // 'login', 'register', 'dashboard', 'docs'
  const [formData, setFormData] = useState({ username: '', email: '', password: '' })
  const [error, setError] = useState('')
  const [message, setMessage] = useState({ text: '', type: '' }) // { text: '...', type: 'success' | 'error' }

  const [transactions, setTransactions] = useState([])
  const [showModal, setShowModal] = useState(null) // 'deposit', 'transfer'
  const [modalData, setModalData] = useState({ amount: '', receiver: '' })

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (token) {
      fetchUserData()
      fetchTransactions()
    } else {
      setLoading(false)
    }
  }, [])

  const fetchUserData = async () => {
    try {
      const res = await accountService.getAccount()
      setUser(res.data)
      setView('dashboard')
    } catch (err) {
      localStorage.removeItem('token')
      setView('login')
    } finally {
      setLoading(false)
    }
  }

  const fetchTransactions = async () => {
    try {
      const res = await transactionService.getTransactions()
      setTransactions(res.data)
    } catch (err) {
      console.error('Failed to fetch transactions')
    }
  }

  const handleLogin = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const res = await accountService.login({
        username: formData.username,
        password: formData.password
      })
      localStorage.setItem('token', res.data.token)
      await fetchUserData()
      await fetchTransactions()
    } catch (err) {
      setError('Invalid credentials')
    } finally {
      setLoading(false)
    }
  }

  const handleRegister = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      await accountService.register(formData)
      setView('login')
      alert('Account created! Please login.')
    } catch (err) {
      setError(err.response?.data?.errors?.[0] || 'Registration failed')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('token')
    setUser(null)
    setView('login')
  }

  const handleTransaction = async (e) => {
    e.preventDefault()
    setLoading(true)
    try {
      if (showModal === 'deposit') {
        await transactionService.deposit({ amount: modalData.amount })
        setMessage({ text: 'Deposit successful!', type: 'success' })
      } else {
        await transactionService.transfer({
          receiver_account_number: modalData.receiver,
          amount: modalData.amount
        })
        setMessage({ text: 'Transfer successful!', type: 'success' })
      }
      setShowModal(null)
      setModalData({ amount: '', receiver: '' })
      await fetchUserData()
      await fetchTransactions()
    } catch (err) {
      setMessage({ text: err.response?.data?.errors?.[0] || 'Transaction failed', type: 'error' })
    } finally {
      setLoading(false)
      setTimeout(() => setMessage({ text: '', type: '' }), 5000)
    }
  }

  if (loading) {
    return (
      <div className="d-flex justify-content-center align-items-center vh-100 bg-dark">
        <Loader2 className="animate-spin" size={48} color="#00d2ff" />
      </div>
    )
  }

  if (view === 'login' || view === 'register') {
    return (
      <div className="auth-page d-flex justify-content-center align-items-center vh-100">
        <div className="glass-card animate-fade-in" style={{ width: '400px' }}>
          <div className="text-center mb-5">
            <ShieldCheck size={48} color="#9d50bb" />
            <h2 className="vibrant-text mt-3">Digit Bank</h2>
            <p className="text-secondary">{view === 'login' ? 'Secure Login' : 'Join the Future'}</p>
          </div>

          <form onSubmit={view === 'login' ? handleLogin : handleRegister}>
            <div className="form-group mb-3">
              <label className="text-secondary small mb-2">Username</label>
              <div className="input-with-icon">
                <User size={18} className="icon" />
                <input
                  type="text"
                  value={formData.username}
                  onChange={(e) => setFormData({ ...formData, username: e.target.value })}
                  placeholder="Username"
                  required
                />
              </div>
            </div>

            {view === 'register' && (
              <div className="form-group mb-3">
                <label className="text-secondary small mb-2">Email</label>
                <div className="input-with-icon">
                  <Mail size={18} className="icon" />
                  <input
                    type="email"
                    value={formData.email}
                    onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                    placeholder="email@example.com"
                    required
                  />
                </div>
              </div>
            )}

            <div className="form-group mb-4">
              <label className="text-secondary small mb-2">Password</label>
              <div className="input-with-icon">
                <Lock size={18} className="icon" />
                <input
                  type="password"
                  value={formData.password}
                  onChange={(e) => setFormData({ ...formData, password: e.target.value })}
                  placeholder="••••••••"
                  required
                />
              </div>
            </div>

            {error && <p className="text-danger small mb-3">{error}</p>}

            <button type="submit" className="btn btn-primary w-100">
              {view === 'login' ? 'Enter Dashboard' : 'Create Account'}
            </button>
          </form>

          <p className="text-center mt-4 text-secondary small">
            {view === 'login' ? "Don't have an account? " : "Already have an account? "}
            <span
              className="vibrant-text cursor-pointer"
              onClick={() => {
                setView(view === 'login' ? 'register' : 'login')
                setError('')
              }}
            >
              {view === 'login' ? 'Sign Up' : 'Log In'}
            </span>
          </p>
        </div>
      </div>
    )
  }

  return (
    <div className="app-shell">
      <nav>
        <div className="logo d-flex align-items-center gap-2">
          <Wallet size={32} color="#00d2ff" />
          <h2 className="vibrant-text">Digit Bank</h2>
        </div>
        <div className="nav-actions d-flex gap-3">
          <button className="btn btn-ghost" onClick={() => setView(view === 'docs' ? 'dashboard' : 'docs')}>
            <ShieldCheck size={20} color="#00d2ff" />
            <span>{view === 'docs' ? 'Dashboard' : 'Help & Docs'}</span>
          </button>
          <button className="btn btn-ghost">
            <User size={20} />
            <span>Profile</span>
          </button>
          <button className="btn btn-primary" onClick={handleLogout} style={{ background: 'linear-gradient(to right, #ff1744, #9d50bb)' }}>
            <LogOut size={20} />
            <span>Logout</span>
          </button>
        </div>
      </nav>

      {view === 'dashboard' ? (
        <>
          <header className="mb-5">
            <h1>Welcome back, <span className="vibrant-text">{user?.username || 'Evans'}</span></h1>
            <p className="text-secondary">Your digital finances are secure and optimized.</p>
          </header>

          <div className="grid-dashboard">
            <div className="glass-card">
              <div className="d-flex justify-content-between align-items-start mb-4">
                <div>
                  <p className="text-secondary mb-1">Available Balance</p>
                  <h2 style={{ fontSize: '2.5rem' }}>${user?.balance || '0.00'}</h2>
                </div>
                <div className="p-3 rounded-circle balance-icon-bg">
                  <Wallet color="#00d2ff" size={32} />
                </div>
              </div>
              <div className="d-flex gap-2">
                <button className="btn btn-primary w-100" onClick={() => setShowModal('deposit')}>
                  <PlusCircle size={18} />
                  <span>Deposit</span>
                </button>
                <button className="btn btn-ghost w-100" onClick={() => setShowModal('transfer')}>
                  <ArrowRightLeft size={18} />
                  <span>Transfer</span>
                </button>
              </div>
            </div>

            <div className="glass-card">
              <h3 className="mb-4">Quick Actions</h3>
              <div className="d-grid gap-2">
                <button className="btn btn-ghost justify-content-start" onClick={() => setShowModal('transfer')}>
                  <ArrowRightLeft size={18} color="#00d2ff" />
                  <span>Send Money</span>
                </button>
                <button className="btn btn-ghost justify-content-start">
                  <ShieldCheck size={18} color="#00c853" />
                  <span>Security Check</span>
                </button>
              </div>
            </div>

            <div className="glass-card" style={{ gridColumn: '1 / -1' }}>
              <div className="d-flex justify-content-between align-items-center mb-4">
                <h3>Recent Transactions</h3>
                <button className="btn btn-ghost">Browse History</button>
              </div>
              <div className="transaction-list">
                {transactions.length > 0 ? transactions.map((tx) => (
                  <div key={tx.id} className="transaction-item d-flex align-items-center justify-content-between p-3 rounded-4 mb-2">
                    <div className="d-flex align-items-center gap-3">
                      <div className="p-2 rounded-circle bg-dark-overlay">
                        <ArrowRightLeft size={18} color={tx.transaction_type === 'DEPOSIT' ? '#00c853' : '#ff1744'} />
                      </div>
                      <div>
                        <p className="mb-0">{tx.transaction_type} {tx.sender_account_number === user?.account_number ? 'to ' + tx.receiver_account_number : (tx.sender_account_number ? 'from ' + tx.sender_account_number : '')}</p>
                        <small className="text-secondary">{new Date(tx.timestamp).toLocaleString()}</small>
                      </div>
                    </div>
                    <p className={tx.transaction_type === 'DEPOSIT' || tx.receiver_account_number === user?.account_number ? 'text-success mb-0 fw-bold' : 'text-danger mb-0 fw-bold'}>
                      {tx.transaction_type === 'DEPOSIT' || tx.receiver_account_number === user?.account_number ? '+' : '-'}${tx.amount}
                    </p>
                  </div>
                )) : <p className="text-center text-secondary py-4">No transactions yet.</p>}
              </div>
            </div>
          </div>
        </>
      ) : (
        <div className="docs-container animate-fade-in">
          <header className="mb-5">
            <h1>System <span className="vibrant-text">Documentation</span></h1>
            <p className="text-secondary">API Endpoints and System Overview</p>
          </header>

          <div className="grid-dashboard">
            <div className="glass-card" style={{ gridColumn: '1 / -1' }}>
              <h3 className="mb-4">Backend API Endpoints</h3>
              <div className="api-list">
                <div className="api-item p-3 rounded-4 mb-3" style={{ background: 'rgba(255,255,255,0.03)' }}>
                  <div className="d-flex gap-3 align-items-center">
                    <span className="badge-post">POST</span>
                    <code>/api/accounts/register/</code>
                    <span className="text-secondary small">- Register a new account</span>
                  </div>
                </div>
                <div className="api-item p-3 rounded-4 mb-3" style={{ background: 'rgba(255,255,255,0.03)' }}>
                  <div className="d-flex gap-3 align-items-center">
                    <span className="badge-post">POST</span>
                    <code>/api/accounts/login/</code>
                    <span className="text-secondary small">- Get authentication token</span>
                  </div>
                </div>
                <div className="api-item p-3 rounded-4 mb-3" style={{ background: 'rgba(255,255,255,0.03)' }}>
                  <div className="d-flex gap-3 align-items-center">
                    <span className="badge-get">GET</span>
                    <code>/api/accounts/me/</code>
                    <span className="text-secondary small">- Get current user account details</span>
                  </div>
                </div>
                <div className="api-item p-3 rounded-4 mb-3" style={{ background: 'rgba(255,255,255,0.03)' }}>
                  <div className="d-flex gap-3 align-items-center">
                    <span className="badge-post">POST</span>
                    <code>/api/transactions/deposit/</code>
                    <span className="text-secondary small">- Deposit funds into your account</span>
                  </div>
                </div>
                <div className="api-item p-3 rounded-4 mb-3" style={{ background: 'rgba(255,255,255,0.03)' }}>
                  <div className="d-flex gap-3 align-items-center">
                    <span className="badge-post">POST</span>
                    <code>/api/transactions/transfer/</code>
                    <span className="text-secondary small">- Transfer funds to another account</span>
                  </div>
                </div>
              </div>
            </div>

            <div className="glass-card">
              <h3 className="mb-4">System Components</h3>
              <ul className="text-secondary small" style={{ listStyle: 'none', padding: 0 }}>
                <li className="mb-2">✅ Django REST Framework Backend</li>
                <li className="mb-2">✅ Kafka Event Streaming</li>
                <li className="mb-2">✅ Audit Consumer Service</li>
                <li className="mb-2">✅ Prometheus Metrics Export</li>
              </ul>
            </div>

            <div className="glass-card">
              <h3 className="mb-4">Architecture</h3>
              <p className="text-secondary small">
                The platform uses the <strong>DTO-Service-Model</strong> pattern.
                Transactions are atomic and emit events to Kafka for persistent auditing.
              </p>
            </div>
          </div>
        </div>
      )}
    </main>

      {
    message.text && (
      <div className={`toast-notification ${message.type} animate-slide-up`}>
        {message.text}
      </div>
    )
  }

  <style dangerouslySetInnerHTML={{
    __html: `
        .d-flex { display: flex; }
        .d-grid { display: grid; }
        .justify-content-center { justify-content: center; }
        .justify-content-between { justify-content: space-between; }
        .justify-content-start { justify-content: flex-start; }
        .align-items-center { align-items: center; }
        .align-items-start { align-items: flex-start; }
        .vh-100 { min-height: 100vh; }
        .gap-2 { gap: 0.5rem; }
        .gap-3 { gap: 1rem; }
        .mt-3 { margin-top: 1rem; }
        .mt-4 { margin-top: 1.5rem; }
        .mb-0 { margin-bottom: 0px; }
        .mb-1 { margin-bottom: 0.25rem; }
        .mb-2 { margin-bottom: 0.5rem; }
        .mb-3 { margin-bottom: 1rem; }
        .mb-4 { margin-bottom: 1.5rem; }
        .mb-5 { margin-bottom: 3rem; }
        .w-100 { width: 100%; }
        .vh-100 { height: 100vh; }
        .fw-bold { font-weight: 700; }
        .small { font-size: 0.875rem; }
        .text-center { text-align: center; }
        .cursor-pointer { cursor: pointer; }
        
        .input-with-icon {
          position: relative;
        }
        .input-with-icon .icon {
          position: absolute;
          left: 15px;
          top: 50%;
          transform: translateY(-50%);
          color: var(--text-secondary);
        }
        .input-with-icon input {
          width: 100%;
          padding: 12px 15px 12px 45px;
          border-radius: 12px;
          border: 1px solid var(--glass-border);
          background: rgba(0, 0, 0, 0.2);
          color: white;
          outline: none;
          transition: var(--transition);
        }
        .input-with-icon input:focus {
          border-color: var(--accent);
          background: rgba(0, 0, 0, 0.3);
        }
        
        .balance-icon-bg { background: rgba(0, 210, 255, 0.1); }
        .bg-dark-overlay { background: rgba(0, 0, 0, 0.2); }
        .transaction-item { background: rgba(255, 255, 255, 0.03); transition: var(--transition); }
        .transaction-item:hover { background: rgba(255, 255, 255, 0.06); }
        
        @keyframes spin {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
        .toast-notification {
          position: fixed; bottom: 30px; right: 30px;
          padding: 15px 25px; border-radius: 12px;
          color: white; font-weight: 500; z-index: 2000;
          backdrop-filter: blur(10px);
          box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        .toast-notification.success { background: rgba(0, 200, 83, 0.9); border: 1px solid rgba(0, 200, 83, 0.3); }
        .toast-notification.error { background: rgba(255, 23, 68, 0.9); border: 1px solid rgba(255, 23, 68, 0.3); }
        
        @keyframes slideUp {
          from { transform: translateY(100px); opacity: 0; }
          to { transform: translateY(0); opacity: 1; }
        }
        .animate-slide-up { animation: slideUp 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); }
        
        .badge-post, .badge-get {
          padding: 4px 8px; border-radius: 6px; font-weight: 700; font-size: 0.7rem;
        }
        .badge-post { background: #49cc90; color: white; }
        .badge-get { background: #61affe; color: white; }
        
        code { background: rgba(255,255,255,0.1); padding: 2px 6px; border-radius: 4px; color: #00d2ff; }
      `}} />

  {
    showModal && (
      <div className="modal-overlay" onClick={() => setShowModal(null)}>
        <div className="glass-card animate-fade-in" style={{ width: '400px' }} onClick={e => e.stopPropagation()}>
          <h3 className="mb-4 text-capitalize">{showModal}</h3>
          <form onSubmit={handleTransaction}>
            {showModal === 'transfer' && (
              <div className="form-group mb-3">
                <label className="text-secondary small mb-2">Receiver Account Number</label>
                <input
                  className="modal-input"
                  type="text"
                  value={modalData.receiver}
                  onChange={e => setModalData({ ...modalData, receiver: e.target.value })}
                  required
                />
              </div>
            )}
            <div className="form-group mb-4">
              <label className="text-secondary small mb-2">Amount ($)</label>
              <input
                className="modal-input"
                type="number"
                step="0.01"
                value={modalData.amount}
                onChange={e => setModalData({ ...modalData, amount: e.target.value })}
                required
              />
            </div>
            <div className="d-flex gap-2">
              <button type="button" className="btn btn-ghost w-100" onClick={() => setShowModal(null)}>Cancel</button>
              <button type="submit" className="btn btn-primary w-100">Confirm</button>
            </div>
          </form>
        </div>
      </div>
    )
  }
    </div >
  )
}

export default App
