import React from 'react'

export default function ComplaintForm(){
  const [description,setDescription] = React.useState('')
  const [dept,setDept] = React.useState('')
  const [file,setFile] = React.useState<File | null>(null)

  const submit = async ()=>{
    const form = new FormData()
    form.append('description', description)
    if(file) form.append('media', file)
    // capture location
    navigator.geolocation.getCurrentPosition(async pos =>{
      form.append('latitude', String(pos.coords.latitude))
      form.append('longitude', String(pos.coords.longitude))
      const token = localStorage.getItem('token')
      await fetch('/api/complaints/', {
        method: 'POST',
        headers: token ? { 'Authorization': `Bearer ${token}` } : undefined,
        body: form
      })
      alert('Submitted')
    }, ()=>alert('Location required'))
  }

  return (
    <div>
      <h2>Raise Complaint</h2>
      <select value={dept} onChange={e=>setDept(e.target.value)}>
        <option value="">Select Department (optional)</option>
        <option>Roads</option>
        <option>Railways</option>
        <option>Bus Stations</option>
        <option>Hospitals</option>
        <option>Sanitation</option>
        <option>Utilities</option>
      </select>
      <textarea value={description} onChange={e=>setDescription(e.target.value)} placeholder="Describe the issue" />
      <input type="file" accept="image/*,video/*" onChange={e=>setFile(e.target.files?.[0]||null)} />
      <button onClick={submit}>Submit</button>
    </div>
  )
}
