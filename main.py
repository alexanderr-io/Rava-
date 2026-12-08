

from fastapi import FastAPI, Request, HTTPException, status
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI()


app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id": 1,
        "name": "Certified",
        "framework": "FastAPI",
        "ambitions": "Canadian AI Engineer",
        "years of exp": 1,
        "comment": "I think i like FastAPI",


    },

    {

        "id": 2,
        "name": "Joe",
        "framework": "Java",
        "ambitions": "Software Engineer at JP Morgan",
        "years of exp": "4",
        "comment": "Don't ever learn Java",
    },

    {

        "id": 3,
        "name": "Brandy",
        "framework": "Flutter",
        "ambitions": "Mobile developer",
        "years of exp": "4",
        "comment": "gradle error is crazy!!!!",
    },

]


@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts})


@app.get("/api/posts")
def get_posts():
    return posts


@app.get("/posts/{post_id}", include_in_schema=False)
def get_post(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            title = post["name"][:50]
            return templates.TemplateResponse(
                request,
                "posts.html",
                {"post":post}
                
                
                
                )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Post not Found")
