import Navbar from "../PublicNavbar/PublicNavbar";
import styles from "./Layout.module.css";

function Layout({ children }) {
    return (
        <>
            <Navbar />

            <main className={styles.container}>
                {children}
            </main>
        </>
    );
}

export default Layout;