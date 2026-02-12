import React from 'react'

export default function Login({onLogin, onSwitchToRegister}:{onLogin:()=>void, onSwitchToRegister?:()=>void}){
  const [email,setEmail] = React.useState('')
  const [password,setPassword] = React.useState('')
  const [loginAsAuthority, setLoginAsAuthority] = React.useState(false)

  const submit = async ()=>{
    try{
      const resp = await fetch('/api/auth/token/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username: email, password })
      })
      const data = await resp.json()
      if(data.access){
        localStorage.setItem('token', data.access)
        // Fetch user info to check role
        const userResp = await fetch('/api/auth/me/', {
          headers: { Authorization: `Bearer ${data.access}` }
        })
        const user = await userResp.json()
        if(loginAsAuthority && user.role !== 'authority'){
          alert('You are not authorized as an authority. Please login as a user or contact admin.')
          localStorage.removeItem('token')
          return
        }
        onLogin()
      } else {
        alert('Login failed')
      }
    }catch(e){
      alert('Network error')
    }
  }

  return (
    <div style={{padding:12}}>
      <h3>Login {loginAsAuthority ? 'as Authority' : 'as User'}</h3>
      <div style={{display:'flex', flexDirection:'column', gap:8}}>
        <input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} />
        <input placeholder="password" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        <label>
          <input type="checkbox" checked={loginAsAuthority} onChange={e=>setLoginAsAuthority(e.target.checked)} />
          Login as Authority
        </label>
        <div style={{display:'flex', gap:8}}>
          <button onClick={submit}>Login</button>
          {onSwitchToRegister && !loginAsAuthority ? <button onClick={onSwitchToRegister}>Register</button> : null}
        </div>
      </div>
    </div>
  )
}
