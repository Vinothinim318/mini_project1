import React, { useState } from "react";
import axios from "axios";
import { useNavigate, Link } from "react-router-dom";
import "./Register.css";

export default function Register() {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const navigate = useNavigate();

    const handleRegister = async (e) => {
        e.preventDefault();

        try {
            const res = await axios.post("http://localhost:8000/register", {
                username,
                password
            });

            if (res.data.message === "Registered successfully") {
                alert("Account created! Login now.");
                navigate("/"); // Move to login
            }

        } catch (err) {
            alert("Username already exists");
        }
    };

    return (
        <div className="register-container">
            <h2>Create Account</h2>

            <form onSubmit={handleRegister}>
                <input
                    type="text"
                    placeholder="Choose username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                />

                <input
                    type="password"
                    placeholder="Choose password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                />

                <button type="submit" className="register-btn">
                    Register
                </button>
            </form>

            <p>Already have an account?</p>
            <Link to="/" className="login-link">Login</Link>
        </div>
    );
}
