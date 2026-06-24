import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Streamlit Compass Recorder", layout="centered")

st.title("📹 Mobile Video Recorder with Compass")
st.write("Apne mobile se video record karein live degrees ke sath.")

# HTML/JS Code for Camera & Compass
html_code = """
<!DOCTYPE html>
<html>
<head>
    <style>
        .container { position: relative; width: 100%; max-width: 450px; margin: auto; background: #000; border-radius: 10px; overflow: hidden;}
        video { width: 100%; height: auto; display: block; }
        .compass-box { position: absolute; top: 15px; left: 50%; transform: translateX(-50%); 
                       background: rgba(0,0,0,0.75); padding: 8px 16px; border-radius: 20px; 
                       font-size: 22px; color: #00ff00; font-family: Arial; font-weight: bold; border: 2px solid #00ff00; }
        .btn-group { display: flex; justify-content: center; gap: 10px; margin-top: 15px; }
        button { padding: 12px 24px; font-size: 16px; border: none; border-radius: 5px; font-weight: bold; cursor: pointer; }
        #start { background: #ff4757; color: white; }
        #stop { background: #2ed573; color: white; }
        button:disabled { background: #747d8c; cursor: not-allowed; }
    </style>
</head>
<body>
    <div class="container">
        <video id="vid" autoplay playsinline muted></video>
        <div id="compass-box" class="compass-box">0° N</div>
    </div>
    <div class="btn-group">
        <button id="start">Start Recording</button>
        <button id="stop" disabled>Stop & Download</button>
    </div>

    <script>
        const video = document.getElementById('vid');
        const compassBox = document.getElementById('compass-box');
        const startBtn = document.getElementById('start');
        const stopBtn = document.getElementById('stop');
        let mediaRecorder, recordedChunks = [];

        // Sensor Permission & Logic
        function startSensor() {
            if (window.DeviceOrientationEvent) {
                window.addEventListener('deviceorientationabsolute', (e) => {
                    let heading = e.webkitCompassHeading || (360 - e.alpha);
                    let degree = Math.round(heading) || 0;
                    const dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
                    const idx = Math.round((degree / 45)) % 8;
                    compassBox.innerText = ${degree}° ${dirs[idx]};
                }, true);
            }
        }

        // Camera Activation
        navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" }, audio: true })
        .then(stream => {
            video.srcObject = stream;
            mediaRecorder = new MediaRecorder(stream);
            mediaRecorder.ondataavailable = e => e.data.size > 0 && recordedChunks.push(e.data);
            mediaRecorder.onstop = () => {
                const blob = new Blob(recordedChunks, { type: 'video/webm' });
                recordedChunks = [];
                const a = document.createElement('a');
                a.href = URL.createObjectURL(blob);
                a.download = Streamlit_Video_${Date.now()}.webm;
                a.click();
            };
        }).catch(err => alert("Camera permission dijiye: " + err));

        startBtn.onclick = () => { startSensor(); mediaRecorder.start(); startBtn.disabled = true; stopBtn.disabled = false; };
        stopBtn.onclick = () => { mediaRecorder.stop(); startBtn.disabled = false; stopBtn.disabled = true; };
    </script>
</body>
</html>
"""

# Streamlit ke andar HTML ko embed karna
components.html(html_code, height=450)