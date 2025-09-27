import React, {useState, useRef} from 'react';
import axios from 'axios';
import CompareImage from 'react-compare-image';
import './index.css';

export default function App(){
  const [file, setFile] = useState(null);
  const [resultUrl, setResultUrl] = useState(null);
  const [loading, setLoading] = useState(false);
  const [progress, setProgress] = useState(0);
  const inputRef = useRef();

  const upload = async () => {
    if(!file) return;
    setLoading(true);
    setResultUrl(null);
    const fd = new FormData();
    fd.append("file", file);
    try {
      const res = await axios.post("http://localhost:8000/enhance", fd, {
        responseType: "blob",
        onUploadProgress: (ev) => setProgress(Math.round((ev.loaded/ev.total)*100))
      });
      const blob = new Blob([res.data]);
      const url = URL.createObjectURL(blob);
      setResultUrl(url);
    } catch (err) {
      alert("Upload failed: " + (err.response?.data?.detail || err.message));
    } finally {
      setLoading(false);
      setProgress(0);
    }
  };

  const onFile = (f) => {
    setFile(f);
    setResultUrl(null);
  }

  return (
    <div className="app-root">
      <header className="topbar">
        <h1 className='Uppercase font-' >Image Enhancer</h1>
        <p className="subtitle">Clean • Upscale • Restore — MVP</p>
      </header>

      <main className="container">
        <div className="card upload-card">
          <div className="upload-left">
            <input ref={inputRef} type="file" style={{ display: 'none' }}  accept="image/*" onChange={e=>onFile(e.target.files[0])} />
            <div className="btn-row">
              <button className="btn primary" onClick={()=> inputRef.current && inputRef.current.click()}>Choose Image</button>
              <button className="btn" onClick={()=>{ setFile(null); setResultUrl(null); inputRef.current.value = null; }}>Clear</button>
              <button className="btn action" disabled={!file || loading} onClick={upload}>{loading ? `Processing ${progress}%` : 'Enhance'}</button>
            </div>
            <p className="hint">Tip: Use portrait or landscape images. Dev-mode upscales x2.</p>
          </div>

          <div className="upload-right">
            {file ? <img src={URL.createObjectURL(file)} className="preview-img" alt="preview" /> : <div className="placeholder">No image selected</div>}
          </div>
        </div>

        {resultUrl && file && (
          <div className="card compare-card">
            <h2>Before / After</h2>
            <CompareImage leftImage={URL.createObjectURL(file)} rightImage={resultUrl} sliderLineWidth={3} handleSize={48}/>
            <div className="download-row">
              <a className="btn primary" href={resultUrl} download="enhanced.png">Download Enhanced</a>
            </div>
          </div>
        )}

        <footer className="footer">Built with ❤️ — Local dev mode. Later: Replicate / Real-ESRGAN support.</footer>
      </main>
    </div>
  );
}
