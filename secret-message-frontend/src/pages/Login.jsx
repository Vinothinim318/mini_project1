import React, { useState } from "react";
import axios from "axios";
import { useNavigate, Link } from "react-router-dom";
import "./Login.css";

export default function Login() {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const navigate = useNavigate();

    const handleLogin = async (e) => {
        e.preventDefault();

        try {
            const res = await axios.post("http://localhost:8000/login", {
                username,
                password
            });

            if (res.data.message === "Login successful") {
                navigate("/dashboard");
            }

        } catch (err) {
            alert("Invalid username or password");
        }
    };

    return (
        <div className="login-container">
            <h2>Login</h2>

            <form onSubmit={handleLogin}>
                <input
                    type="text"
                    placeholder="Enter username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                />

                <input
                    type="password"
                    placeholder="Enter password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                />

                <button type="submit" className="login-btn">
                    Login
                </button>
            </form>

            <div className="register-link">
                <p>Don't have an account?</p>
                <Link to="/register" className="register-btn">
                    Create Account
                </Link>
            </div>
        </div>
    );
}
