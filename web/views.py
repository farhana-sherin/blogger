from django.shortcuts import render, reverse
from django.http.response import HttpResponseRedirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login as auth_login, logout as auth_logout


from web.models import Category ,Tag , Blog,Author





def index(request):
    category=Category.objects.all()
    tag=Tag.objects.all()
    author=Author.objects.all()
    blog=Blog.objects.all()
    

    context={
        'category':category,
         'tag':tag,
         'author':author,
         'blog':blog
    }
    
    
    return render(request,'web/index.html',context=context)


def login(request):
    if request.method =='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')


        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request,user)
            return HttpResponseRedirect(reverse('web:index'))
        
        else:  
            return render(request,'web/login.html')
        
    else:
        return render(request,'web/login.html')



def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        password=request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            password=password

        )
        user.save()

        author=Author.objects.create(
           user=user 
        )
        author.save()

        return HttpResponseRedirect(reverse('web:login'))
    else:   
        return render(request,'web/register.html')
    


@login_required(login_url='/login')
def create(request):
    user=request.user
    author=Author.objects.get(user=user)
  
    category =Category.objects.all()
    
    

    if request.method =="POST" :
        title=request.POST.get('title')
        image=request.FILES.get('image')
        s_description=request.POST.get('short_description')
        description=request.POST.get('description')
        category=request.POST.get('category')
        category=Category.objects.get(id=category)
        

        blog=Blog.objects.create(
            heading=title,
            image=image,
            categorys=category,
            descritption=s_description,
            long_des=description,
            author=author
        )
        blog.save()

        return HttpResponseRedirect(reverse('web:index'))



    context={
     "category": category
    }
    return render(request,'web/create.html',context=context)







def logout(request):
    auth_logout(request)
    return HttpResponseRedirect(reverse('web:login'))


def blog(request,id):
    blog=Blog.objects.get(id=id)
    blogs=Blog.objects.all()[:3]

    context={
        "blog":blog,
        "blogs":blogs
    }


    return render(request,'web/blog.html', context=context)





@login_required(login_url='/login')
def account(request):
    user=request.user
    author=Author.objects.get(user=user)

    blog=Blog.objects.filter(author=author)
   
    

    



    context={
        "blog":blog,
        "author":author
    }
    return render(request,'web/account.html',context=context)



def delete(request, id):
    blog=Blog.objects.get(id=id)
    blog.delete()

    return HttpResponseRedirect(reverse('web:account'))


def edit(request, id):
       
    
    category =Category.objects.all()
    
    blog=Blog.objects.get(id=id)

    if request.method =="POST" :
        title=request.POST.get('title')
        image=request.FILES.get('image')
        s_description=request.POST.get('short_description')
        description=request.POST.get('description')
        category=request.POST.get('category')
        category=Category.objects.get(id=category)
        

        blog.heading=title
        blog.image=image
        blog.categorys=category
        blog.descritption=s_description
        blog.long_des=description
        
        blog.save()

        return HttpResponseRedirect(reverse('web:index'))


    context={
    "category": category,
    'blog':blog
    }
    return render(request,'web/create.html',context=context)











    
    




