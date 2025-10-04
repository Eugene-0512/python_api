import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.app:app", host="localhost", log_level="info")

#  ------    uvicorn main:app --reload  python main.py
#"app.app:app", host="localhost", log_level="info"
# pip install -r .\requirement.txt          install all needed in requrement
# pip install --upgrade pip                 upgrade pip
# pip list                                  to see whats runnung
# .\venv\Scripts\activate                   activate new environment

#  ------    uvicorn main:app --reload  python main.py
#"app.app:app", host="localhost", log_level="info"
# pip install -r .\requirement.txt          install all needed in requrement
# pip install --upgrade pip                 upgrade pip
#python.exe -m pip install --upgзrade pip
# pip list                                  to see whats runnung
# .\venv\Scripts\activate                   activate new environment
# new venv file python -m venv
# python main.py                   to start


# python main.py                   to start

"""
in cli linux

    Registration
Request

curl \
-H "Content-Type: application/json" \
-X POST \
-d "{\"email\": \"king.arthur@camelot.bt\",\"password\": \"guinevere\"}" \
http://localhost:8000/auth/register


    Response¶
You'll get a JSON response looking like this:
{
    "access_token":"eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VyX2lkIjoiNGZkMzQ3N2ItZWNjZi00ZWUzLThmN2QtNjhhZDcyMjYxNDc2IiwiYXVkIjoiZmFzdGFwaS11c2VyczphdXRoIiwiZXhwIjoxNTg3ODE4NDI5fQ.anO3JR8-WYCozZ4_2-PQ2Ov9O38RaLP2RAzQIiZhteM",
    "token_type": "bearer"
}


    Get my profile
export TOKEN="eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VyX2lkIjoiNGZkMzQ3N2ItZWNjZi00ZWUzLThmN2QtNjhhZDcyMjYxNDc2IiwiYXVkIjoiZmFzdGFwaS11c2VyczphdXRoIiwiZXhwIjoxNTg3ODE4NDI5fQ.anO3JR8-WYCozZ4_2-PQ2Ov9O38RaLP2RAzQIiZhteM";
curl \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $TOKEN" \
-X GET \
http://localhost:8000/users/me


    Response¶
You'll get a JSON response looking like this:
{
    "id": "4fd3477b-eccf-4ee3-8f7d-68ad72261476",
    "email": "king.arthur@camelot.bt",
    "is_active": true,
    "is_superuser": false
}

   Update my profile
curl \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $TOKEN" \
-X PATCH \
-d "{\"password\": \"lancelot\"}" \
http://localhost:8000/users/me

    Response
{
    "id": "4fd3477b-eccf-4ee3-8f7d-68ad72261476",
    "email": "king.arthur@camelot.bt",
    "is_active": true,
    "is_superuser": false
}





"""