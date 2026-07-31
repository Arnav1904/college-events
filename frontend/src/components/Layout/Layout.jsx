import ClubNavbar from "../ClubNavbar/ClubNavbar";
import PublicNavbar from "../PublicNavbar/PublicNavbar";

import styles from "./Layout.module.css";

function Layout({ children }) {

    const token = localStorage.getItem("token");

    return (
        <>
            {token ? <ClubNavbar /> : <PublicNavbar />}

            <main className={styles.container}>
                {children}
            </main>
        </>
    );
}

export default Layout;