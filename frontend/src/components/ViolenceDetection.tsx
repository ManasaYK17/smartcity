import React from 'react'

export default function ViolenceDetection(){
  const [recording,setRecording] = React.useState(false)
  const [file,setFile] = React.useState<File|null>(null)

  const submit = async ()=>{
    if(!file) return alert('Record a short video first')
    const form = new FormData()
    form.append('video', file)
    const token = localStorage.getItem('token')
    const res = await fetch('/api/ai/violence-detect/', { method: 'POST', body: form, headers: token?{ 'Authorization': `Bearer ${token}` } : undefined })
    const data = await res.json()
    alert(JSON.stringify(data))
  }

  const onFile = (e:React.ChangeEvent<HTMLInputElement>)=>{
    setFile(e.target.files?.[0]||null)
  }

  return (
    <div>
      <h2>Violence Detection</h2>
      <p>Record a short video and submit for analysis.</p>
      <input type="file" accept="video/*" onChange={onFile} />
      <button onClick={submit}>Analyze</button>
    </div>
  )
}
