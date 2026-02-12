import React from 'react'
import Home from './components/Home'
import ComplaintForm from './components/ComplaintForm'
import ViolenceDetection from './components/ViolenceDetection'
import BottomNav from './components/BottomNav'
import Login from './components/Login'
import Register from './components/Register'
import AuthorityDashboard from './components/AuthorityDashboard'
import PoliceDashboard from './components/PoliceDashboard'

export default function App(){
  const [view,setView] = React.useState<'home'|'complaint'|'violence'|'dashboard'>('home')
  const [token, setToken] = React.useState<string | null>(localStorage.getItem('token'))
  const [user, setUser] = React.useState<any>(null)
  const [authView, setAuthView] = React.useState<'login'|'register'>('register')

  const handleLogout = ()=>{
    localStorage.removeItem('token')
    setToken(null)
  }
  React.useEffect(()=>{
    if(!token) { setUser(null); return }
    fetch('/api/auth/me/', { headers: { Authorization: `Bearer ${token}` } }).then(r=>r.json()).then(d=>setUser(d))
  },[token])

  return (
    <div className="app">
      <header style={{padding:8, borderBottom:'1px solid #eee'}}>
        <strong>SmartCity</strong>
        <span style={{float:'right'}}>
          {token ? <button onClick={handleLogout}>Logout</button> : null}
        </span>
      </header>
      {!token ? (
        authView === 'login' ? (
          <Login onLogin={()=>setToken(localStorage.getItem('token'))} onSwitchToRegister={()=>setAuthView('register')} />
        ) : (
          <Register onRegistered={(tok)=>{ if(tok) setToken(tok); else setAuthView('login') }} />
        )
      ) : (
        <>
          {view==='home' && <Home />}
          {view==='complaint' && <ComplaintForm />}
          {view==='violence' && <ViolenceDetection />}
          {view==='dashboard' && (user?.role === 'authority' ? <AuthorityDashboard /> : user?.role === 'police' ? <PoliceDashboard /> : <div style={{padding:12}}>No dashboard available for your role</div>)}
          <BottomNav onNavigate={(v)=>setView(v)} />
        </>
      )}
    </div>
  )
}
