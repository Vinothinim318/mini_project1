import { useState } from "react";
import "./Encrypt.css";

function Encrypt() {
    const [file, setFile] = useState(null);
    const [text, setText] = useState("");
    const [downloadUrl, setDownloadUrl] = useState("");

    const handleEncrypt = async () => {
        const formData = new FormData();
        formData.append("image", file);
        formData.append("text", text);

        const res = await fetch("http://127.0.0.1:8000/encrypt", {
            method: "POST",
            body: formData
        });

        if (!res.ok) {
            alert("Encryption failed");
            return;
        }

        const blob = await res.blob();
        const url = window.URL.createObjectURL(blob);
        setDownloadUrl(url);
    };

    return (
        <div className="encrypt-container">
            <h2>Encrypt Message into Image</h2>

            <input type="file" accept="image/*"
                onChange={(e) => setFile(e.target.files[0])} />

            <textarea placeholder="Enter secret text"
                onChange={(e) => setText(e.target.value)} />

            <button onClick={handleEncrypt}>Encrypt</button>

            {downloadUrl && (
                <a href={downloadUrl} download="encrypted.png">
                    Download Encrypted Image
                </a>
            )}
        </div>
    );
}

export default Encrypt;
