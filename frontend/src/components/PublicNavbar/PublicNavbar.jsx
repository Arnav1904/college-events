import { Link } from "react-router-dom";
import styles from "./Navbar.module.css";

function PublicNavbar() {

    return (

        <nav className={styles.navbar}>

            <div className={styles.logo}>

                <Link
                    to="/"
                    style={{
                        textDecoration: "none",
                        color: "inherit",
                    }}
                >
                    College Events
                </Link>

            </div>

            <div className={styles.user}>

                <Link to="/login">

                    Club Login

                </Link>

            </div>

        </nav>

    );

}

export default PublicNavbar;