from flask import render_template, redirect, url_for, request
from flask_login import login_required, current_user
from datetime import datetime, timezone
from flask_app.links import links_bp
from flask_app.links.forms import LinkForm
from flask_app.extensions import mongo
from flask_app.links.utils import fetch_preview
from bson import ObjectId



@links_bp.route("/")
def index():
    #Public vs private links
    if current_user.is_authenticated:
        query = {
            "$or": [
                {"is_public": True},
                {"user_id": current_user.id}
            ]
        }
    else:
        query = {"is_public": True}

    links = list(mongo.db.links.find(query).sort("created_at", -1))

    for link in links:
        link["comments"] = list(
        mongo.db.comments.find({"link_id": link["_id"]}).sort("created_at", 1)
    )    
        
    return render_template("links/index.html", links=links)

@links_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_link():
    form = LinkForm()
    if form.validate_on_submit():
        try:
            title, description = fetch_preview(form.url.data)
        except Exception as e:
            print("Preview failed:", e)
            title, description = "", ""

        mongo.db.links.insert_one({
            "user_id": current_user.id,
            "url": form.url.data,
            "annotation": form.annotation.data,
            "tags": [t.strip() for t in form.tags.data.split(",") if t.strip()],
            "title": title,
            "description": description,
            "is_public": form.is_public.data,
            "comments": [],
            "created_at": datetime.now(timezone.utc)
        })

        return redirect(url_for("links.index"))

    return render_template("links/new.html", form=form)


@links_bp.route("/delete/<link_id>", methods=["POST"])
@login_required
def delete_link(link_id):
    mongo.db.links.delete_one({
        "_id": ObjectId(link_id),
        "user_id": current_user.id
    })
    return redirect(url_for("links.index"))


@links_bp.route("/comment/<link_id>", methods=["POST"])
@login_required
def add_comment(link_id):
    mongo.db.comments.insert_one({
        "link_id": ObjectId(link_id),
        "user": current_user.username,
        "text": request.form["text"],
        "created_at": datetime.utcnow()
    })
    return redirect(url_for("links.index"))
