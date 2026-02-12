import React from 'react'

export default function Register({onRegistered}:{onRegistered:(token?:string)=>void}){
  const [email,setEmail] = React.useState('')
  const [password,setPassword] = React.useState('')

  const submit = async ()=>{
    try{
      const resp = await fetch('/api/auth/register/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
      })
      if(!resp.ok){
        const txt = await resp.text()
        alert('Registration failed: ' + txt)
        return
      }
      // auto login
      const tokenResp = await fetch('/api/auth/token/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username: email, password })
      })
      const data = await tokenResp.json()
      if(data.access){
        localStorage.setItem('token', data.access)
        onRegistered(data.access)
      } else {
        onRegistered()
      }
    }catch(e){
      alert('Network error')
    }
  }

  return (
    <div style={{padding:12}}>
      <h3>Register</h3>
      <div style={{display:'flex', flexDirection:'column', gap:8}}>
        <input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} />
        <input placeholder="password" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        <div style={{display:'flex', gap:8}}>
          <button onClick={submit}>Create Account</button>
        </div>
      </div>
    </div>
  )
}
