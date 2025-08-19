from django.shortcuts import render, redirect, get_object_or_404
from .models import Member
from .forms import MemberForm


def main(request):
    return render(request, "main.html")


def my_first_html(request):
    mymembers = Member.objects.all().values()
    context = {"mymembers": mymembers}
    return render(request, "myfirst.html", context)


def all(request):
    mymembers = Member.objects.all().values()
    context = {"mymembers": mymembers}
    return render(request, "all_members.html", context)


def details(request, id):
    mymember = get_object_or_404(Member, id=id)
    context = {"mymember": mymember}
    return render(request, "details.html", context)


def create_member(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("all")
    else:
        form = MemberForm()
    return render(request, "member_form.html", {"form": form, "title": "Create member"})


def edit_member(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("details", id=member.id)
    else:
        form = MemberForm(instance=member)
    return render(request, "member_form.html", {"form": form, "title": "Edit member"})


def delete_member(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == "POST":
        member.delete()
        return redirect("all")
    return render(request, "member_confirm_delete.html", {"member": member})
