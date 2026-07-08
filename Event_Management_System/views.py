from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Event Management System API</title>
        <style>
            body{
                font-family: Arial, sans-serif;
                background:#f4f6f9;
                margin:0;
                padding:40px;
            }
            .container{
                max-width:900px;
                margin:auto;
                background:white;
                padding:30px;
                border-radius:10px;
                box-shadow:0 0 10px rgba(0,0,0,.1);
            }
            h1{
                color:#0d6efd;
            }
            table{
                width:100%;
                border-collapse:collapse;
                margin-top:20px;
            }
            th,td{
                padding:12px;
                border-bottom:1px solid #ddd;
                text-align:left;
            }
            a{
                color:#0d6efd;
                text-decoration:none;
            }
            a:hover{
                text-decoration:underline;
            }
            footer{
                margin-top:30px;
                color:#666;
            }
        </style>
    </head>

    <body>

        <div class="container">

            <h1>🎉 Event Management System API</h1>

            <p>
                Welcome to the Event Management System backend.
                This REST API provides authentication, event management,
                registrations, attendance tracking and notifications.
            </p>

            <table>

                <tr>
                    <th>Endpoint</th>
                    <th>Description</th>
                </tr>

                <tr>
                    <td><a href="/swagger/">Swagger Documentation</a></td>
                    <td>Interactive API documentation</td>
                </tr>

                <tr>
                    <td><a href="/api/auth/register/">Register</a></td>
                    <td>Create a new account</td>
                </tr>

                <tr>
                    <td><a href="/api/auth/login/">Login (JWT)</a></td>
                    <td>Obtain Access and Refresh Tokens</td>
                </tr>

                <tr>
                    <td><a href="/api/events/">Events</a></td>
                    <td>Manage events</td>
                </tr>

                <tr>
                    <td><a href="/api/registrations/">Registrations</a></td>
                    <td>Manage event registrations</td>
                </tr>

                <tr>
                    <td><a href="/api/notifications/">Notifications</a></td>
                    <td>User notifications</td>
                </tr>

            </table>

            <footer>

                <strong>Version:</strong> 1.0.0

            </footer>

        </div>

    </body>
    </html>
    """)