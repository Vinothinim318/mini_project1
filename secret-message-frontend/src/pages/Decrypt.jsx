import { useState } from "react";
import "./Decrypt.css";

function Decrypt() {
    const [file, setFile] = useState(null);
    const [message, setMessage] = useState("");

    const handleDecrypt = async () => {
        const formData = new FormData();
        formData.append("image", file);

        const res = await fetch("http://127.0.0.1:8000/decrypt", {
            method: "POST",
            body: formData
        });

        const data = await res.json();

        if (data.message) {
            setMessage(data.message);
        } else {
            setMessage("No message found");
        }
    };

    return (
  <div className="decrypt-container">
    <div className="decrypt-card">
      <h2>Decrypt Hidden Text</h2>

      <input className="file-input" type="file" accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
      />

      <button className="decrypt-button" onClick={handleDecrypt}>
          Decrypt
      </button>

      {message && (
        <div className="result-box">
          <h3>Hidden Message:</h3>
          <div>{message}</div>
        </div>
      )}
    </div>
  </div>
);

}

export default Decrypt;
