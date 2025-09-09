document.addEventListener("DOMContentLoaded", () => {
    const fileInput = document.querySelector("input[type='file']");
    const uploadBtn = document.querySelector("button");
    
    if (fileInput) {
        fileInput.addEventListener("change", () => {
            if (fileInput.files.length > 0) {
                uploadBtn.innerText = "Upload: " + fileInput.files[0].name;
            }
        });
    }

    const searchBox = document.getElementById("searchInput");
    if (searchBox) {
        searchBox.addEventListener("keyup", function () {
            let filter = searchBox.value.toUpperCase();
            let table = document.querySelector("#forecastTable table");
            let rows = table.getElementsByTagName("tr");
            
            for (let i = 1; i < rows.length; i++) {
                let td = rows[i].getElementsByTagName("td")[0];
                if (td) {
                    let txtValue = td.textContent || td.innerText;
                    rows[i].style.display = 
                        txtValue.toUpperCase().indexOf(filter) > -1 ? "" : "none";
                }
            }
        });
    }
});
