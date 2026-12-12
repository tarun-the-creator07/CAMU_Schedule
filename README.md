# Ex08 CAMU Schedule using Bootstrap
## Date:30/11/2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
```
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CAMU Schedule</title>

    <!-- Step 4: Bootstrap CDN -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="d-flex flex-column min-vh-100 bg-light">
    <!-- Header -->
    <header class="bg-primary text-white text-center py-3 shadow">
        <h1 class="h3 mb-0">CAMU Class Schedule</h1>
        <p class="mb-0">SS TARUN (26009016)</p>
    </header>

    <!-- College Logo -->
    <div class="text-center bg-white py-3">
        <img src="{% static 'schedule/images/logo.png' %}"
             alt="Saveetha Engineering College"
             class="img-fluid" style="max-height: 120px;">
    </div>

    <!-- Steps 5 & 6: Table -->
    <main class="container my-4 flex-grow-1">
        <div class="table-responsive">
            <table class="table table-bordered table-striped table-hover text-center align-middle">
                <thead class="table-dark">
                    <tr>
                        <th>Day / Time</th>
                        <th>8:00 – 9:30</th>
                        <th>9:45 – 11:15</th>
                        <th>1:15 – 2:45</th>
                        <th>3:00 – 4:30</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <th class="table-secondary">Monday</th>
                        <td>FWAD</td><td>PYTHON</td>
                        <td>FREE</td><td>EMPD</td>
                    </tr>
                    <tr>
                        <th class="table-secondary">Tuesday</th>
                        <td>FWAD</td><td>MATHS</td><td>MATHS</td>
                        <td>FREE</td>
                    </tr>
                    <tr>
                        <th class="table-secondary">Wednesday</th>
                        <td>CA</td><td colspan="3" class="table-warning">FREE</td>
                    </tr>
                    <tr>
                        <th class="table-secondary">Thursday</th>
                        <td>PYTHON</td><td>CA</td><td>EDM</td>
                        <td>FREE</td>
                    </tr>
                    <tr>
                        <th class="table-secondary">Friday</th>
                        <td>PYTHON</td><td colspan="3" class="table-warning">FREE</td>
                    </tr>
                    <tr>
                        <th class="table-secondary">Saturday</th>
                        <td>FREE</td><td>EDM</td><td>FWAD</td>
                        <td>EMPD</td>
                    </tr>
                </tbody>
            </table>
        </div>
    </main>

    <!-- Step 7: Footer -->
    <footer class="bg-dark text-white text-center py-3 mt-auto">
        <small>&copy; 2026 CAMU Schedule. All rights reserved.</small>
    </footer>

</body>
</html>

```


## OUTPUT:


![alt text](image.png)


## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
