import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Streamlit Compass Recorder", layout="centered")

st.title("📹 Mobile Video Recorder with Compass")
st.write("Apne mobile se video record karein live degrees ke sath.")

# UPDATED HTML/JS Code with explicit permission catchers
html_code = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        .container { position: relative; width: 100%; max-width: 450px; margin: auto; background: #000; border-radius: 10px; overflow: hidden;}
        video { width: 100%; height: auto; display: block; background: #222; min-height: 250px; }
        .compass-box { position: absolute; top: 15px; left: 50%; transform: translateX(-50%); 
                       background: rgba(0,0,0,0.75); padding: 8px 16px; border-radius: 20px; 
                       font-size: 22px; color: #00ff00; font-family: Arial; font-weight: bold; border: 2px solid #00ff00; z-index: 999; }
        .btn-group { display: flex; justify-content: center; gap: 10px; margin-top: 15px; }
        button { padding: 12px 24px; font-size: 16px; border: none; border-radius: 5px; font-weight: bold; cursor: pointer; }
        #start { background: #ff4757; color: white; }
        #stop { background: #2ed573; color: white; }
        button:disabled { background: #747d8c; cursor: not-allowed; }
    </style>
</head>
<body>
    <div class="container">
        <div id="compass-box" class="compass-box">0° N</div>
        <video id="vid" autoplay playsinline muted></video>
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

        // Camera Activation Function
        async function activateCamera() {
            try {
                const constraints = { 
                    video: { facingMode: { ideal: "environment" } }, 
                    audio: true 
                };
                const stream = await navigator.mediaDevices.getUserMedia(constraints);
                video.srcObject = stream;
                
                mediaRecorder = new MediaRecorder(stream);
                mediaRecorder.ondataavailable = e => e.data.size > 0 && recordedChunks.push(e.data);
                mediaRecorder.onstop = () => {
                    const blob = new Blob(recordedChunks, { type: 'video/webm' });
                    recordedChunks = [];
                    const a = document.createElement('a');
                    a.href = URL.createObjectURL(blob);
                    a.download = Compass_Video_${Date.now()}.webm;
                    a.click();
                };
                return true;
            } catch (err) {
                alert("Camera Initialization Failed: " + err.message + "\\nMake sure browser permissions are allowed.");
                return false;
            }
        }

        // Compass Orientation Event Listener
        function initSensor() {
            if (window.DeviceOrientationEvent) {
                if (typeof DeviceOrientationEvent.requestPermission === 'function') {
                    DeviceOrientationEvent.requestPermission()
                    .then(state => {
                        if(state === 'granted') {
                            window.addEventListener('deviceorientationabsolute', handleMotion, true);
                        }
                    }).catch(console.error);
                } else {
                    window.addEventListener('deviceorientationabsolute', handleMotion, true);
                    window.addEventListener('deviceorientation', handleMotion, true);
                }
            }
        }

        function handleMotion(e) {
            let heading = e.webkitCompassHeading || (360 - e.alpha);
            let degree = Math.round(heading) || 0;
            const dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
            const idx = Math.round((degree / 45)) % 8;
            compassBox.innerText = ${degree}° ${dirs[idx]};
        }

        // Click Handler
        startBtn.onclick = async () => {
            initSensor();
            const hasCamera = await activateCamera();
            if (hasCamera) {
                mediaRecorder.start();
                startBtn.disabled = true;
                stopBtn.disabled = false;
                startBtn.innerText = "Recording...";
            }
        };

        stopBtn.onclick = () => {
            if(mediaRecorder && mediaRecorder.state !== "inactive") {
                mediaRecorder.stop();
            }
            startBtn.disabled = false;
            stopBtn.disabled = true;
            startBtn.innerText = "Start Recording";
        };
    </script>
</body>
</html>
"""

# HTML block with feature policies allowed (Camera and Microphone access inside iframe)
components.html(html_code, height=450)
