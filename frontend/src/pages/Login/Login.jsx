import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import { login } from "../../api/auth";

import styles from "./Login.module.css";


function Login() {

    const navigate = useNavigate();

    const [clubCode, setClubCode] = useState("");
    const [password, setPassword] = useState("");

    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState(false);
    const [error, setError] = useState("");

    useEffect(() => {

        const token = localStorage.getItem("token");

        if (token) {
            navigate("/dashboard");
        }

    }, [navigate]);

    async function handleLogin(event) {

        event.preventDefault();

        setLoading(true);
        setError("");

        try {

            const data = await login(
                clubCode,
                password
            );

            localStorage.setItem(
                "token",
                data.access_token
            );

            localStorage.setItem(
                "club_name",
                data.club_name
            );

            setSuccess(true);

            setTimeout(() => {

                navigate("/dashboard");

            }, 500);

        }

        catch {

            setError(
                "Invalid club code or password."
            );

        }

        finally {

            setLoading(false);

        }

    }

    return (

        <div className={styles.container}>

            <div className={styles.card}>

                <h1>Club Login</h1>

                <p>
                    Sign in to manage your club events.
                </p>

                {error && (

                    <div className={styles.errorBox}>

                        ⚠ {error}

                    </div>

                )}

                <form onSubmit={handleLogin}>

                    <input
                        type="text"
                        placeholder="Club Code"
                        value={clubCode}
                        onChange={(e) => {

                            setClubCode(e.target.value);

                            setError("");

                        }}
                    />

                    <input
                        type="password"
                        placeholder="Password"
                        value={password}
                        onChange={(e) => {

                            setPassword(e.target.value);

                            setError("");

                        }}
                    />

                    <button
                        disabled={loading}
                    >

                        {loading
                            ? "⏳ Authenticating..."
                            : success
                                ? "✓ Login Successful"
                                : "Login"}

                    </button>

                </form>

                <p className={styles.footer}>

                    Forgot password?    

                    <br />

                     pls contact system administrator

                </p>

            </div>

        </div>

    );

}

export default Login;