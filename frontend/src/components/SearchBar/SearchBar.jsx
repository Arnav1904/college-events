import styles from "./SearchBar.module.css";

function SearchBar({
    value,
    onChange,
}) {

    return (

        <div className={styles.container}>

            <input
                type="text"
                placeholder="Search by event or club..."
                value={value}
                onChange={(e) => onChange(e.target.value)}
            />

        </div>

    );

}

export default SearchBar;