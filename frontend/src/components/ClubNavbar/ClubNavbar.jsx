import { Link, useNavigate } from "react-router-dom";
import styles from "./Navbar.module.css";

function ClubNavbar() {

    const navigate = useNavigate();

    function handleLogout() {

    localStorage.removeItem("token");
    localStorage.removeItem("club_name");

    navigate("/");

}
    return (
        <nav className={styles.navbar}>

            <div className={styles.logo}>
                College Events
            </div>

            <div className={styles.links}>

            <Link to="/dashboard">Dashboard</Link>

            <Link to="/discover">Discover</Link>

            <Link to="/create-event">Create Event</Link>

            </div>

            <div className={styles.user}>

                {localStorage.getItem("club_name")}

                <button
                    onClick={handleLogout}
                >
                    Logout

                </button>

            </div>

        </nav>
    );
}

export default ClubNavbar;