    function bodyload(){
        // ── Page Setup ─────────────────────────────────────────────────
        document.querySelector(".btn-success").innerHTML = "Success! From JavaScript!";
        document.getElementById("js-image").src = "/static/images/default.jpeg";


        // ── Modal Button Assignments ───────────────────────────────────
        document.getElementById("open-basic-modal").onclick   = openBasicModal;
        document.getElementById("close-basic-modal").onclick     = closeBasicModal;
        document.getElementById("close-basic-modal-btn").onclick = closeBasicModal;

        document.getElementById("open-confirm-modal").onclick = openConfirmModal;
        document.getElementById("confirm-delete-btn").onclick  = confirmDelete;
        document.getElementById("close-confirm-modal").onclick = closeConfirmModal;
        document.getElementById("confirm-cancel-btn").onclick  = closeConfirmModal;

        document.getElementById("open-form-modal").onclick    = openFormModal;
        document.getElementById("form-modal-submit").onclick = submitFormModal;
        document.getElementById("close-form-modal").onclick  = closeFormModal;
        document.getElementById("form-modal-cancel").onclick = closeFormModal;

        loadvalues()

    }

<!-- 12. Events Practice -->
    function clickme(){
        alert("Button clicked! This is an alert from JavaScript.");
        console.warn("Button was clicked! This message is logged in the console.");
    }

    function inputtextusingquerystring(){
        // URLSearchParams correctly extracts a specific key from the query string
        const params = new URLSearchParams(window.location.search);
        const inputtext = params.get("inputtext");  // gets only the value of "inputtext"
        if (inputtext !== null) {
            document.querySelector("#ev-keyup-input").value = inputtext;
        }
    }

    function eventspracticeinput(){
        var x= document.getElementById("ev-keyup-input").value;
        document.getElementById("ev-output").innerHTML="You typed: "+x;
    }

// ── Select dropdown — Change event + Add/Remove options ───────────
    function selectChanged() {
        var val = document.getElementById("ev-change-select").value;
        document.getElementById("ev-select-val").innerHTML = val ? "✅ Selected: <b>" + val + "</b>" : "— nothing selected —";
    }

    function addSelectOption() {
        var newVal = prompt("Enter new option value (e.g. React):");
        if (!newVal || newVal.trim() === "") return;
        var select = document.getElementById("ev-change-select");
        var option = document.createElement("option");
        option.value     = newVal.trim().toLowerCase();
        option.text = newVal.trim();
        select.appendChild(option);   // ← appendChild adds new <option> to <select>
    }

    function removeSelectOption() {
        var select = document.getElementById("ev-change-select");
        if (select.selectedIndex <= 0) {
            alert("Please select an option first, then click Remove.");
            return;
        }
        select.remove(select.selectedIndex);   // ← removes selected <option>
        document.getElementById("ev-select-val").innerHTML = "— option removed —";
    }

// ── Select dropdown — Change event + Add/Remove options ───────────USING ARRAY APPROACH
    var selectOptions = [];  // will be populated from API on page load

    // loadvalues() fetches categories from fakestoreapi and populates the dropdown
    // It is async because fetch() is async — we use await to wait for the response
    // Called once in bodyload() so the dropdown is ready when the page loads
    // renderSelectDropdown() — renders dropdown FROM the selectOptions array (no fetch)
    // Called by addclick() and removeclick() so they don't re-fetch and lose added values
    function renderSelectDropdown() {
        document.getElementById("ev-change-select").innerHTML = "";
        for (var category of selectOptions) {
            var option = document.createElement("option");
            option.value = category;
            option.text  = category;
            document.getElementById("ev-change-select").appendChild(option);
        }
        document.getElementById("ev-select-val").innerHTML = `total number of options: ${selectOptions.length}`;
    }

    // loadvalues() — fetches from API ONCE on page load, then calls renderSelectDropdown()
    async function loadvalues(){
        try {
            const response = await fetch("https://fakestoreapi.com/products/categories");
            if (!response.ok) throw new Error("HTTP error! status: " + response.status);
            const data = await response.json();   // data = ["electronics","jewelery","men's clothing","women's clothing"]
            selectOptions = data;                  // store in array so addclick/removeclick work
            renderSelectDropdown();               // ← render from array (not inline)
        } catch(err) {
            document.getElementById("ev-select-val").innerHTML = "❌ Failed to load categories: " + err.message;
            console.error(err);
        }
    }

    function addclick(){
        var newVal = prompt("Enter new option value (e.g. React):");
        if (!newVal || newVal.trim() === "") return;          // guard: empty/cancel
        newVal = newVal.trim();
        if (selectOptions.indexOf(newVal) === -1) {
            selectOptions.push(newVal);
            selectOptions.sort();
            renderSelectDropdown();               // ← re-render from array (NOT loadvalues — that re-fetches!)
        } else {
            alert(`Option already exists!: ${newVal}`);
        }
    }

    function removeclick(){
        var selectoptionname = document.getElementById("ev-change-select").value;
        var selectedIndex = selectOptions.indexOf(selectoptionname);
        var flag = confirm(`Delete ${selectoptionname}\nAre you sure want to delete?`);
        if (flag) {
            selectOptions.splice(selectedIndex, 1);
            renderSelectDropdown();               // ← re-render from array (NOT loadvalues!)
        }
    }


// 13. Form Validation

        // ── Read all field values ──────────────────────────────────────────
    function formUsername() {
        var username = document.getElementById("val-username").value;
        if (username.length < 3) {
            document.getElementById("err-username").innerHTML = "❌ Username must be at least 3 characters.";
            return false;
        } else {
            document.getElementById("err-username").innerHTML = "✅ Username looks good!";
            return true;
        }
    }

    function formEmail() {
        var email = document.getElementById("val-email").value;
        if (email === "" || !email.includes("@") || !email.includes(".")) {
            document.getElementById("err-email").innerHTML = "❌ Enter a valid email address.";
            return false;
        } else {
            document.getElementById("err-email").innerHTML = "✅ Email looks good!";
            return true;
        }
    }

    function formPassword() {
        var password = document.getElementById("val-password").value;
        if (password.length < 6) {
            document.getElementById("err-password").innerHTML = "❌ Password must be at least 6 characters.";
            return false;
        } else {
            document.getElementById("err-password").innerHTML = "✅ Password looks good!";
            return true;
        }
    }

    function formConfirmPassword() {
        var password = document.getElementById("val-password").value;
        var confirm  = document.getElementById("val-confirm").value;
        if (confirm === "" || confirm !== password) {
            document.getElementById("err-confirm").innerHTML = "❌ Passwords do not match.";
            return false;
        } else {
            document.getElementById("err-confirm").innerHTML = "✅ Passwords match!";
            return true;
        }
    }

    function formAge() {
        var age = parseInt(document.getElementById("val-age").value);
        if (isNaN(age) || age < 18 || age > 100) {
            document.getElementById("err-age").innerHTML = "❌ Age must be between 18 and 100, and age must be a number";
            return false;
        } else {
            document.getElementById("err-age").innerHTML = "✅ Age looks good!";
            return true;
        }
    }

    var regExp=/ /;
    function countrychanged(){
        var countryname  = document.getElementById("val-country").value;
        var flag         = document.getElementById("val-country-flag");    // ✅ img element
        var mobilenumber = document.getElementById("val-mobile");          // ✅ input element
        var flags = {
            "india"     : "https://flagcdn.com/w80/in.png",
            "usa"       : "https://flagcdn.com/w80/us.png",
            "uk"        : "https://flagcdn.com/w80/gb.png",
            "australia" : "https://flagcdn.com/w80/au.png",
            "japan"     : "https://flagcdn.com/w80/jp.png"
        };

        if (countryname == "india") {
            flag.src                 = flags["india"];
            flag.style.display       = "block";               // ✅ show flag
            mobilenumber.placeholder = "+91 and 10 digits";
            regExp = /^\+91\s?\d{10}$/;


        } else if (countryname == "usa") {
            flag.src                 = flags["usa"];
            flag.style.display       = "block";               // ✅ show flag
            mobilenumber.placeholder = "+1(425) 555-0100";
            regExp = /^\+1\(\d{3}\)\s\d{3}-\d{4}$/;

        } else if (countryname == "uk") {
            flag.src                 = flags["uk"];
            flag.style.display       = "block";               // ✅ show flag
            mobilenumber.placeholder = "+44 20 7946 0958";
            regExp = /^\+44\s\d{2}\s\d{4}\s\d{4}$/;

        } else if (countryname == "japan") {
            flag.src                 = flags["japan"];
            flag.style.display       = "block";               // ✅ show flag
            mobilenumber.placeholder = "+81 3-1234-5678";
            regExp = /^\+81\s\d{1}-\d{4}-\d{4}$/;

        } else if (countryname == "australia") {
            flag.src                 = flags["australia"];
            flag.style.display       = "block";               // ✅ show flag
            mobilenumber.placeholder = "+61 2 1234 5678";
            regExp = /^\+61\s\d{1}\s\d{4}\s\d{4}$/;

        } else {
            flag.style.display       = "none";                // hide if nothing selected
            mobilenumber.placeholder = "Enter mobile number";
            regExp = / /;
        }
    }

    // ── Enable/Disable submit button based on whether all fields are filled ──
    // Called on every oninput/onchange — enables button only when ALL fields have a value
    function checkFormFilled() {
        var username = document.getElementById("val-username").value;
        var email    = document.getElementById("val-email").value;
        var password = document.getElementById("val-password").value;
        var confirm  = document.getElementById("val-confirm").value;
        var age      = document.getElementById("val-age").value;
        var mobile   = document.getElementById("val-mobile").value;
        var country  = document.getElementById("val-country").value;

        var btn = document.getElementById("val-submit");

        if (username && email && password && confirm && age && mobile && country) {
            btn.disabled = false;   // all fields filled → enable button
        } else {
            btn.disabled = true;    // something empty → keep disabled
        }
    }

    function validateForm() {

        var u = formUsername();
        var e = formEmail();
        var p = formPassword();
        var c = formConfirmPassword();
        var a = formAge();

        // ── Read values here so they are available in this function ──
        var username     = document.getElementById("val-username").value;
        var email        = document.getElementById("val-email").value;
        var atpos        = email.indexOf('@');
        var id           = email.substring(0, atpos);        // ✅ fixed: (0, atpos)
        var domain       = email.substring(atpos + 1);
        var age          = document.getElementById("val-age").value;
        var mobilenumber = document.getElementById("val-mobile").value;

        if (u && e && p && c && a && mobilenumber.match(regExp)) {
            document.getElementById("val-output").innerHTML =
                `✅ Your username is <b>${username}</b>, email is <b>${email}</b> in which id is <span style="color:#007bff">${id}</span> and domain is <span style="color:#e83e8c">${domain}</span> and your age is <b>${age}</b>. and your mobile number is <b>${mobilenumber}</b>`;
        } else {
            document.getElementById("val-output").innerHTML =
                `❌ Please fix the errors above before submitting. For mobile number check ${document.getElementById("val-mobile").placeholder}`;
        }
    }


// 14. All Input Types for JS

    function checkboxChanged(){
        var selected=[]
        if (document.getElementById("chk-html").checked) selected.push("HTML");
        if (document.getElementById("chk-css").checked)  selected.push("CSS");
        if (document.getElementById("chk-js").checked)   selected.push("JavaScript");
        if (document.getElementById("chk-py").checked)   selected.push("Python");
        document.getElementById("chk-val").innerHTML ="selected values are:"+(selected.length ? selected.join(", ") : "None are selected at the moment");

    }

    /*Using getElementsByName approach (needs name attribute on checkboxes)
        function checkboxChanged2() {
            var checkboxes = document.getElementsByName("skills");  // all must have name="skills"
            var selected = [];
            for (var i = 0; i < checkboxes.length; i++) {
                if (checkboxes[i].checked) {
                    selected.push(checkboxes[i].value);  // collect checked ones
                }
            }
            document.getElementById("chk-val").innerHTML = "Selected: " + (selected.length ? selected.join(", ") : "—");
    }*/

        function radioChanged() {
        var radios = document.getElementsByName("level");
        for (var i = 0; i < radios.length; i++) {
            if (radios[i].checked) {
                document.getElementById("rad-val").innerHTML = "Selected: " + radios[i].value;
            }
        }
    }

    function rangeChanged() {
    document.getElementById("range-val").innerHTML = document.getElementById("inp-range").value;
    }

    function colorChanged() {
        var hex = document.getElementById("inp-color").value;
        document.getElementById("color-val").innerHTML = hex;
        document.getElementById("color-val").style.color = hex;
    }

    function dateChanged() {
    document.getElementById("date-val").innerHTML = "Selected date: " + document.getElementById("inp-date").value;
    }

    function fileChanged(){
            var file=document.getElementById("inp-file").files[0]
            document.getElementById("file-name").innerHTML=file?file.name :"no file chosen"
    }


// ------------------------16. Dynamic List

var rowCount = 1;

// Called on every keystroke in list-input → enables/disables Add button
function listInputChanged() {
    var input = document.getElementById("list-input").value;
    document.getElementById("list-add-btn").disabled = !input;  // enable only if has value
}

function addvalue() {
    var input = document.getElementById("list-input").value;
    if (input === "") { alert("Please enter a value"); return; }

    var tr      = document.createElement("tr");
    var tdNo    = document.createElement("td");
    var tdValue = document.createElement("td");
    var tdBtn   = document.createElement("td");

    tdNo.innerHTML    = rowCount;
    tdValue.innerHTML = input;
    tdBtn.innerHTML   = '<button class="btn btn-danger" style="padding:4px 10px; font-size:12px;" onclick="this.closest(\'tr\').remove(); updateCount()">Remove</button>';

    tdNo.style.cssText    = "padding:8px; border:1px solid #dee2e6; text-align:center;";
    tdValue.style.cssText = "padding:8px; border:1px solid #dee2e6;";
    tdBtn.style.cssText   = "padding:8px; border:1px solid #dee2e6; text-align:center;";

    tr.appendChild(tdNo);
    tr.appendChild(tdValue);
    tr.appendChild(tdBtn);

    document.getElementById("dynamic-list").appendChild(tr);  // row added first
    rowCount++;
    document.getElementById("list-input").value = "";
    document.getElementById("list-add-btn").disabled = true;   // disable after adding (input is now empty)
    updateCount();   // ← count checked AFTER row is added
}

function updateCount() {
    var count = document.getElementById("dynamic-list").getElementsByTagName("tr").length;
    document.getElementById("list-count").innerHTML = "Total items: " + count;
    document.getElementById("list-clear-btn").disabled = count === 0;  // ← correct place
}

function removeall() {
    document.getElementById("dynamic-list").innerHTML = "";
    document.getElementById("list-count").innerHTML  = "Total items: 0";
    document.getElementById("list-clear-btn").disabled = true;
    rowCount = 1;
}


// ══════════════════════════════════════════════════════════════════
// ALTERNATIVE WAY — Same Dynamic List using JS Array (for comparison)
// ══════════════════════════════════════════════════════════════════
//
// CURRENT WAY  → rows stored directly in DOM (<tbody>)
//                createElement → appendChild → data lives in HTML only
//                Cannot sort, filter, or send to server easily
//
// ALTERNATIVE  → rows stored in a JS array first
//                array is the "source of truth" → DOM is drawn FROM array
//                Can sort, filter, send to server via JSON.stringify(items)



var items = [];   // ← JS array stores all added items as strings

function listInputChanged_arr() {
    var input = document.getElementById("list-input").value;
    document.getElementById("list-add-btn").disabled = !input;
}

function addvalue_arr() {
    var input = document.getElementById("list-input").value;
    if (input === "") { alert("Please enter a value"); return; }

    items.push(input);   // ← Step 1: save to array (not DOM yet)

    renderTable_arr();   // ← Step 2: redraw entire table FROM array

    document.getElementById("list-input").value = "";
    document.getElementById("list-add-btn").disabled = true;
}

// Draws the full table by looping through the items array
function renderTable_arr() {
    var tbody = document.getElementById("dynamic-list");
    tbody.innerHTML = "";   // ← clear existing DOM rows first

    for (var i = 0; i < items.length; i++) {
        var tr      = document.createElement("tr");
        var tdNo    = document.createElement("td");
        var tdValue = document.createElement("td");
        var tdBtn   = document.createElement("td");

        tdNo.innerHTML    = i + 1;          // serial number from loop index
        tdValue.innerHTML = items[i];        // value from array

        // ← Remove button: passes index i to removeItem_arr()
        tdBtn.innerHTML = '<button class="btn btn-danger" style="padding:4px 10px; font-size:12px;" onclick="removeItem_arr(' + i + ')">Remove</button>';

        tdNo.style.cssText    = "padding:8px; border:1px solid #dee2e6; text-align:center;";
        tdValue.style.cssText = "padding:8px; border:1px solid #dee2e6;";
        tdBtn.style.cssText   = "padding:8px; border:1px solid #dee2e6; text-align:center;";

        tr.appendChild(tdNo);
        tr.appendChild(tdValue);
        tr.appendChild(tdBtn);
        tbody.appendChild(tr);
    }

    // Update count, sort button and clear button
    document.getElementById("list-count").innerHTML = "Total items: " + items.length;
    document.getElementById("list-sort-btn").disabled  = items.length === 0;
    document.getElementById("list-clear-btn").disabled = items.length === 0;
}

// Remove one item by index → splice from array → re-render
function removeItem_arr(index) {
    items.splice(index, 1);   // ← remove 1 item at position index from array
    renderTable_arr();         // ← re-render from updated array
}

// Clear all → empty the array → re-render
function removeall_arr() {
    items = [];               // ← reset array to empty
    renderTable_arr();
}

// Bonus: Sort items alphabetically → sort array → re-render

function sortItems_arr() {
    items.sort();             // ← sort the array A→Z
    renderTable_arr();         // ← DOM re-drawn from sorted array
}

// Bonus: Send to server → JSON.stringify the array → POST
function sendToServer_arr() {
    console.log(JSON.stringify(items));   // ← e.g. ["Apple","Banana","Cherry"]
    // fetch("/api/save", { method:"POST", body: JSON.stringify(items) });
}

// ── Key difference ────────────────────────────────────────────────
// Current (DOM)  → this.closest('tr').remove()  — removes from HTML only
// Array way      → items.splice(index,1)        — removes from array, re-renders
//
// Current (DOM)  → rowCount++ to track serial numbers
// Array way      → loop index (i+1) always correct even after removals
//
// Current (DOM)  → cannot sort without re-doing everything
// Array way      → items.sort() → renderTable() → done ✅
// ══════════════════════════════════════════════════════════════════






<!-- 23. Modals --> // ── MODAL FUNCTIONS — Basic JS style ──────────────────────────────

    // Open modal — just change display style to show the overlay
    function openBasicModal() {
        document.getElementById("basic-modal").style.display = "flex";
    }

    function openConfirmModal() {
        document.getElementById("confirm-modal").style.display = "flex";
    }

    function openFormModal() {
        document.getElementById("form-modal").style.display = "flex";
    }

    // Close modal — hide the overlay
    function closeBasicModal() {
        document.getElementById("basic-modal").style.display = "none";
    }

    function closeConfirmModal() {
        document.getElementById("confirm-modal").style.display = "none";
    }

    function closeFormModal() {
        document.getElementById("form-modal").style.display = "none";
    }

    // Confirm Delete button — read nothing, just show message using innerHTML
    function confirmDelete() {
        document.getElementById("modal-output").innerHTML = "✅ Confirmed! Item deleted.";
        closeConfirmModal();
    }

    // Form Modal Submit — read input values using .value, display using innerHTML
    function submitFormModal() {
        var name  = document.getElementById("modal-name").value;
        var email = document.getElementById("modal-email").value;
        var city  = document.getElementById("modal-city").value;

        // Checkbox
        availablestatus = "";
        checkbox = document.getElementById("modal-switch");
        if (checkbox.checked) {
            availablestatus = " | Available: ✅ Yes";
        } else {
            availablestatus = " | Available: ❌ No";
        }

        // ── City → Image mapping (object used like a dictionary) ──────
        var cityImages = {
            "newyork" : "/static/images/default.jpeg",
            "london"  : "/static/images/India.jpeg",
            "tokyo"   : "/static/images/SrinivasaRao.jpeg",
            "sydney"  : "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/Sydney_Australia._%288354297900%29.jpg/320px-Sydney_Australia._%288354297900%29.jpg"
        };

        // Pick image based on selected city — if city selected AND exists in object
        var imgHTML = "";
        if (city !== "" && cityImages[city]) {
            imgHTML = "<br><img src='" + cityImages[city] + "' alt='" + city + "' style='width:100%; border-radius:8px; margin-top:10px;'>";
        }

        // Write everything into output box using innerHTML
        document.getElementById("modal-output").innerHTML =
            "📝 Name: <b>" + name + "</b>" +
            " | Email: <b>" + email + "</b>" +
            " | City: <b>" + city + "</b>" +
            availablestatus +
            imgHTML;   // ← city image injected dynamically based on selection

        closeFormModal();
    }


// 24.── EMI Widget Functions ───────────────────────────────────────────

    // Slider moved → update textbox + label
    function AmountChange() {
        var val = document.getElementById("emi-amount").value;
        document.getElementById("emi-amount-text").value    = val;
        document.getElementById("emi-amount-val").innerHTML = Number(val).toLocaleString("en-IN");
    }

    function YearChange() {
        var val = document.getElementById("emi-tenure").value;
        document.getElementById("emi-tenure-text").value    = val;
        document.getElementById("emi-tenure-val").innerHTML = val;
    }

    function RateChange() {
        var val = document.getElementById("emi-rate").value;
        document.getElementById("emi-rate-text").value    = val;
        document.getElementById("emi-rate-val").innerHTML = val;
    }

    // Textbox changed → update slider + label
    function AmountTextboxChange() {
        var val = document.getElementById("emi-amount-text").value;
        document.getElementById("emi-amount").value         = val;
        document.getElementById("emi-amount-val").innerHTML = Number(val).toLocaleString("en-IN");
    }

    function YearTextboxChange() {
        var val = document.getElementById("emi-tenure-text").value;
        document.getElementById("emi-tenure").value         = val;
        document.getElementById("emi-tenure-val").innerHTML = val;
    }

    function RateTextboxChange() {
        var val = document.getElementById("emi-rate-text").value;
        document.getElementById("emi-rate").value         = val;
        document.getElementById("emi-rate-val").innerHTML = val;
    }

    // ── EMI Calculate & Reset ──────────────────────────────────────────
    function calculateEMI() {
        var P = parseFloat(document.getElementById("emi-amount").value);   // Principal
        var n = parseFloat(document.getElementById("emi-tenure").value);   // Tenure in months
        var r = parseFloat(document.getElementById("emi-rate").value) / 12 / 100;  // Monthly rate

        // EMI Formula: P * r * (1+r)^n / ((1+r)^n - 1)
        var emi          = P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1);
        var totalPayment = emi * n;
        var totalInterest = totalPayment - P;

        // Write results using innerHTML
        document.getElementById("emi-result").innerHTML   = "₹ " + Math.round(emi).toLocaleString("en-IN");
        document.getElementById("emi-total").innerHTML    = "₹ " + Math.round(totalPayment).toLocaleString("en-IN");
        document.getElementById("emi-interest").innerHTML = "₹ " + Math.round(totalInterest).toLocaleString("en-IN");
        document.getElementById("emi-principal").innerHTML= "₹ " + Math.round(P).toLocaleString("en-IN");

        // Progress bar — principal vs interest split
        var principalPct = (P / totalPayment * 100).toFixed(1);
        var interestPct  = (totalInterest / totalPayment * 100).toFixed(1);
        document.getElementById("emi-bar-principal").style.width = principalPct + "%";
        document.getElementById("emi-bar-interest").style.width  = interestPct  + "%";
    }

    function resetEMI() {
        // Reset sliders to default values
        document.getElementById("emi-amount").value  = 500000;
        document.getElementById("emi-tenure").value  = 24;
        document.getElementById("emi-rate").value    = 8;

        // Reset textboxes
        document.getElementById("emi-amount-text").value = 500000;
        document.getElementById("emi-tenure-text").value = 24;
        document.getElementById("emi-rate-text").value   = 8;

        // Reset labels
        document.getElementById("emi-amount-val").innerHTML = "5,00,000";
        document.getElementById("emi-tenure-val").innerHTML = "24";
        document.getElementById("emi-rate-val").innerHTML   = "8";

        // Reset results
        document.getElementById("emi-result").innerHTML    = "₹ —";
        document.getElementById("emi-total").innerHTML     = "₹ —";
        document.getElementById("emi-interest").innerHTML  = "₹ —";
        document.getElementById("emi-principal").innerHTML = "₹ —";

        // Reset progress bars
        document.getElementById("emi-bar-principal").style.width = "0%";
        document.getElementById("emi-bar-interest").style.width  = "0%";
    }

// ══════════════════════════════════════════════════════════════════
// ALTERNATIVE WAY — Same EMI Widget in fewer lines (for reference)
// ══════════════════════════════════════════════════════════════════
//
// CURRENT WAY  → 6 separate functions (AmountChange, YearChange, RateChange,
//                AmountTextboxChange, YearTextboxChange, RateTextboxChange)
//                + called one by one in bodyload()
//
// ALTERNATIVE  → 1 generic function + 1 config array + 1 loop
//                The loop auto-wires ALL sliders and textboxes in bodyload()
//
/*

// ── Step 1: One generic sync function ─────────────────────────────
// Instead of 6 separate functions, one function handles any widget.
// source   = the element that just changed (slider OR textbox)
// slider   = the range input id
// text     = the number input id
// label    = the display span/div id
// isAmount = true → format with Indian commas (₹1,00,000)
//            false → show plain number (months / %)

function syncEMI(source, slider, text, label, isAmount) {
    var val = document.getElementById(source).value;
    document.getElementById(slider).value         = val;   // keep slider in sync
    document.getElementById(text).value           = val;   // keep textbox in sync
    document.getElementById(label).innerHTML      = isAmount
                                                    ? Number(val).toLocaleString("en-IN")
                                                    : val;
}

// ── Step 2: Config array — one object per widget row ──────────────
// Instead of hardcoding ids 6 times, describe each widget once here.

var emiWidgets = [
    { slider: "emi-amount", text: "emi-amount-text", label: "emi-amount-val", isAmount: true  },
    { slider: "emi-tenure", text: "emi-tenure-text", label: "emi-tenure-val", isAmount: false },
    { slider: "emi-rate",   text: "emi-rate-text",   label: "emi-rate-val",   isAmount: false },
];

// ── Step 3: Loop — wires all listeners + initializes labels ───────
// In bodyload(), instead of calling 6 functions one by one:
//   AmountChange(); YearChange(); RateChange(); ...
// Replace with just this one loop:

emiWidgets.forEach(function(w) {
    // Wire slider → sync textbox + label
    document.getElementById(w.slider).oninput = function() {
        syncEMI(w.slider, w.slider, w.text, w.label, w.isAmount);
    };
    // Wire textbox → sync slider + label
    document.getElementById(w.text).oninput = function() {
        syncEMI(w.text, w.slider, w.text, w.label, w.isAmount);
    };
    // Initialize label on page load (same as calling AmountChange() etc.)
    syncEMI(w.slider, w.slider, w.text, w.label, w.isAmount);
});

*/
// ══════════════════════════════════════════════════════════════════
// 25. Fetch JSON — Load data from a test API (jsonplaceholder.typicode.com)
// ══════════════════════════════════════════════════════════════════

// Stores last fetched data so we can show/hide raw JSON
var lastFetchedData = null;
// Current sort state for fetch table (column name + direction)
var fetchSort = { column: null, direction: "asc" };

// Toggle sort for the fetch table when header is clicked
function toggleFetchSort(column, columns) {
    if (!lastFetchedData || !Array.isArray(lastFetchedData)) return;
    // If clicking the same column, flip direction, otherwise sort asc
    if (fetchSort.column === column) {
        fetchSort.direction = fetchSort.direction === "asc" ? "desc" : "asc";
    } else {
        fetchSort.column = column;
        fetchSort.direction = "asc";
    }

    // perform sort (non-destructive if possible, but we sort in-place)
    lastFetchedData.sort(function(a, b) {
        var va = a[column];
        var vb = b[column];

        // Normalize undefined/null
        if (va === undefined || va === null) va = "";
        if (vb === undefined || vb === null) vb = "";

        // Numeric compare when both are numbers
        var na = Number(va);
        var nb = Number(vb);
        if (!isNaN(na) && !isNaN(nb)) {
            return fetchSort.direction === "asc" ? na - nb : nb - na;
        }

        // String compare (case-insensitive)
        va = String(va).toLowerCase();
        vb = String(vb).toLowerCase();
        if (va < vb) return fetchSort.direction === "asc" ? -1 : 1;
        if (va > vb) return fetchSort.direction === "asc" ? 1 : -1;
        return 0;
    });

    // Re-render using the same columns so header arrows update
    renderFetchTable(lastFetchedData, columns);
}

// ── Fetch Users — GET /users ───────────────────────────────────────
async function fetchUsers() {
    setFetchStatus("⏳ Loading users...", "#007bff");
    try {
        const response = await fetch("https://jsonplaceholder.typicode.com/users");
        if (!response.ok) throw new Error("HTTP error! status: " + response.status);
        const data = await response.json();   // parse JSON response → JS array
        lastFetchedData = data;
        renderFetchTable(data, ["id", "name", "username", "email", "phone", "website"]);
        setFetchStatus("✅ " + data.length + " users loaded", "#28a745");
        document.getElementById("fetch-clear-btn").disabled = false;
        document.getElementById("raw-json-btn").disabled    = false;
    } catch (err) {
        setFetchStatus("❌ Error: " + err.message, "#dc3545");
    }
}

// ── Fetch Posts — GET /posts ───────────────────────────────────────
async function fetchPosts() {
    setFetchStatus("⏳ Loading posts...", "#007bff");
    try {
        const response = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=10");
        if (!response.ok) throw new Error("HTTP error! status: " + response.status);
        const data = await response.json();
        lastFetchedData = data;
        renderFetchTable(data, ["id", "userId", "title", "body"]);
        setFetchStatus("✅ " + data.length + " posts loaded (showing first 10)", "#28a745");
        document.getElementById("fetch-clear-btn").disabled = false;
        document.getElementById("raw-json-btn").disabled    = false;
    } catch (err) {
        setFetchStatus("❌ Error: " + err.message, "#dc3545");
    }
}

// ── Render data as an HTML table ───────────────────────────────────
// data    = array of objects (from JSON)
// columns = list of keys to display as columns
function renderFetchTable(data, columns) {
    var container = document.getElementById("fetch-result");

    // ── Build table header ────────────────────────────────────────
    // Headers are clickable and will call toggleFetchSort(column, columns)
    var thead = "<thead><tr style='background:#007bff; color:white;'>";
    for (var col of columns) {
        // show sort arrow if this column is currently sorted
        var arrow = "";
        if (fetchSort.column === col) {
            arrow = fetchSort.direction === "asc" ? " ▲" : " ▼";
        }
        thead += "<th style='padding:10px; border:1px solid #dee2e6; text-transform:capitalize; cursor:pointer;' onclick=\"toggleFetchSort('" + col + "', ['" + columns.join("','") + "'])\">" + col + arrow + "</th>";
    }
    thead += "</tr></thead>";

    // ── Build table rows ─────────────────────────────────────────
    var tbody = "<tbody>";
    for (var item of data) {
        tbody += "<tr style='border-bottom:1px solid #dee2e6;'>";
        for (var col of columns) {
            var val = item[col] !== undefined ? item[col] : "—";
            // Truncate long text (like post body) to 60 chars
            if (typeof val === "string" && val.length > 60) val = val.substring(0, 60) + "...";
            tbody += "<td style='padding:8px 10px; border:1px solid #dee2e6; font-size:13px;'>" + val + "</td>";
        }
        tbody += "</tr>";
    }
    tbody += "</tbody>";

    container.innerHTML =
        "<table style='width:100%; border-collapse:collapse;'>" +
        thead + tbody +
        "</table>";

    // Also update raw JSON view if it's currently visible
    document.getElementById("fetch-raw").textContent = JSON.stringify(data, null, 2);
    document.getElementById("fetch-raw").style.display = "none";   // reset to hidden on new fetch
    document.getElementById("raw-json-btn").textContent = "Show Raw JSON";
}

// ── Toggle raw JSON view ───────────────────────────────────────────
function toggleRawJSON() {
    var raw = document.getElementById("fetch-raw");
    var btn = document.getElementById("raw-json-btn");
    if (raw.style.display === "none") {
        raw.textContent  = JSON.stringify(lastFetchedData, null, 2);
        raw.style.display = "block";
        btn.textContent   = "Hide Raw JSON";
    } else {
        raw.style.display = "none";
        btn.textContent   = "Show Raw JSON";
    }
}

// ── Clear results ──────────────────────────────────────────────────
function clearFetchResults() {
    document.getElementById("fetch-result").innerHTML  = "";
    document.getElementById("fetch-raw").style.display = "none";
    document.getElementById("fetch-raw").textContent   = "";
    document.getElementById("raw-json-btn").textContent = "Show Raw JSON";
    document.getElementById("raw-json-btn").disabled   = true;
    document.getElementById("fetch-clear-btn").disabled = true;
    lastFetchedData = null;
    setFetchStatus("", "");
}

// ── Set status message ─────────────────────────────────────────────
function setFetchStatus(msg, color) {
    var el = document.getElementById("fetch-status");
    el.textContent   = msg;
    el.style.color   = color;
}


