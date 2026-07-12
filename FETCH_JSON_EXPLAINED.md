# Section 25 — Fetch JSON Explained Step by Step

> This document explains every line of the fetchUsers(), fetchPosts(),
> renderFetchTable(), toggleRawJSON(), clearFetchResults() and setFetchStatus()
> functions from practice.js — in plain English, step by step.

---

## What does this section do?

It fetches real data from a free public test API on the internet,
parses the JSON response, and displays it as an HTML table on the page.
No login or API key needed — jsonplaceholder.typicode.com is a dummy REST API
used by developers for learning and testing.

---

## 1. The Global Variable

```javascript
var lastFetchedData = null;
```

- Stores the last fetched data (array of users or posts).
- Used by toggleRawJSON() to show/hide the raw JSON without re-fetching.
- Starts as null — means nothing has been fetched yet.

---

## 2. fetchUsers() — Step by Step

```javascript
async function fetchUsers() {
```
- async means this function is asynchronous — it can await (pause and wait)
  for a Promise to finish without blocking the rest of the page.


```javascript
    setFetchStatus("Loading users...", "#007bff");
```
- Immediately shows a blue "Loading..." message to the user.

```javascript
    try {
```
- Opens a try block — if anything inside fails, execution jumps to catch.

```javascript
        const response = await fetch("https://jsonplaceholder.typicode.com/users");
```
- fetch(url) sends an HTTP GET request to the URL.
- Returns a Promise — we use await to pause here until the server responds.
- response is the raw HTTP response object (not the data yet).

```javascript
        if (!response.ok) throw new Error("HTTP error! status: " + response.status);
```
- response.ok is true if HTTP status is 200-299 (success).
- If false (404, 500 etc.), we manually throw an error.
- Without this check, fetch() would NOT throw on 404/500 — only on network failure.

```javascript
        const data = await response.json();
```
- response.json() reads the response body and parses JSON text into a JS array.
- Also async, so we await it.
- data is now a JavaScript array of user objects:
  [ { id:1, name:"Leanne Graham", email:"..." }, { id:2, ... } ]

```javascript
        lastFetchedData = data;
```
- Store the fetched data in the global variable for toggleRawJSON() to use later.

```javascript
        renderFetchTable(data, ["id", "name", "username", "email", "phone", "website"]);
```
- Call renderFetchTable() to build an HTML table from the data.
- Second argument = list of columns to show.

```javascript
        setFetchStatus("✅ 10 users loaded", "#28a745");
```
- Update status label to green success message.

```javascript
    } catch (err) {
        setFetchStatus("Error: " + err.message, "#dc3545");
    }
```
- If anything went wrong, error lands here.
- Shows red error message. Page does NOT crash — this is the value of try/catch.

---

## 3. fetchPosts() — Same pattern, different URL

```javascript
const response = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=10");
```
- ?_limit=10 is a query parameter — tells the API to return only 10 posts.
- Without it, the API returns 100 posts.
- Everything else works exactly like fetchUsers().

---

## 4. renderFetchTable(data, columns) — Step by Step

```javascript
function renderFetchTable(data, columns) {
```
- Takes two arguments:
  - data  = JS array of objects (users or posts)
  - columns = list of field names to show as table columns

```javascript
    var thead = "";
    for (var col of columns) {
        thead += "<th>" + col + "</th>";
    }
```
- Builds the table header row by looping over column names.
- Each column name becomes a th cell.

```javascript
    for (var item of data) {           // outer loop: each user/post
        for (var col of columns) {     // inner loop: each column
            var val = item[col];       // dynamic property access
```
- item[col] accesses the field dynamically using column name as key.
- Example: col = "email", item = { email: "test@test.com" }
  → item[col] = "test@test.com"
- If field does not exist → shows "—" as fallback.

```javascript
            if (typeof val === "string" && val.length > 60)
                val = val.substring(0, 60) + "...";
```
- Truncates long text (like post body) to 60 characters + "..."
  so the table does not stretch too wide.

```javascript
    container.innerHTML = "<table>" + thead + tbody + "</table>";
```
- Sets the HTML of the result container to the fully built table.
- Replaces whatever was there before automatically.

---

## 5. toggleRawJSON() — Show / Hide Raw JSON

```javascript
raw.textContent = JSON.stringify(lastFetchedData, null, 2);
```
- JSON.stringify(data, null, 2) converts JS object back to a JSON string.
- null = no replacer, 2 = indent with 2 spaces → pretty-printed JSON.
- Toggling display between "none" and "block" shows/hides the raw JSON panel.

---

## 6. clearFetchResults() — Reset Everything

- Clears the table (innerHTML = "")
- Hides the raw JSON panel
- Disables the Clear and Raw JSON buttons
- Resets lastFetchedData = null
- Clears the status message
- Page goes back to initial state as if no fetch was done.

---

## 7. setFetchStatus(msg, color) — Helper

```javascript
function setFetchStatus(msg, color) {
    var el = document.getElementById("fetch-status");
    el.textContent = msg;
    el.style.color = color;
}
```
- Simple helper that updates the status label text and colour.
- Called from fetchUsers(), fetchPosts(), clearFetchResults().

---

## 8. Visual Flow Diagram

```
User clicks "Fetch Users" button
        |
        v
fetchUsers() called
        |
        |-- setFetchStatus("Loading...", blue)
        |
        v
fetch("https://...typicode.com/users")    <- HTTP GET request sent
        |
        v  (network round trip — async, browser does not freeze)
        |
response received
        |
        |-- response.ok? ---- NO ---> throw Error -> catch -> show error
        |
        v YES
response.json()    <- parse JSON text -> JS array
        |
        v
lastFetchedData = data
        |
        v
renderFetchTable(data, columns)    <- build HTML table from array
        |
        v
setFetchStatus("10 users loaded", green)
        |
        v
Enable Clear + Raw JSON buttons
        |
        v
User sees table on screen
```

---

## 9. Key Concepts Used

| Concept              | Used where                        |
|----------------------|-----------------------------------|
| async/await          | All fetch functions               |
| fetch()              | HTTP GET request to API           |
| response.ok          | Check for HTTP error status       |
| response.json()      | Parse JSON response body          |
| try/catch            | Handle network and HTTP errors    |
| JSON.stringify()     | Pretty-print raw JSON             |
| innerHTML            | Inject HTML table into page       |
| item[col]            | Dynamic object property access    |
| ?_limit=10           | URL query parameter to limit data |

---

## 10. What is jsonplaceholder.typicode.com?

- A free, public fake REST API for testing and learning.
- No signup, no API key needed.
- Returns realistic dummy data (users, posts, comments, todos, photos).
- Available endpoints:
  - GET /users       -> 10 users
  - GET /posts       -> 100 posts (use ?_limit=10 to get first 10)
  - GET /comments    -> 500 comments
  - GET /todos       -> 200 todos
  - GET /photos      -> 5000 photos

---

*Last updated: June 2026*

