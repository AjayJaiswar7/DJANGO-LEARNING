from django.shortcuts import render

# Create your views here.

def electronicProduct(request):
    
    prodcut_dict = {
        'heaading': 'Welcome to Electronic Shop Products',
        'product1' : 'Dell',
        'product2' : 'HP',
        'product3' : 'Apple'
        
    }
    return render(request, 'product.html', prodcut_dict)


def toyProduct(request):
    prodcut_dict = {
        'heaading': 'Welcome to Toys Shop Products',
        'product1' : 'Racing Car',
        'product2' : 'Aeroplane',
        'product3' : 'Drone'
        
    }
    return render(request, 'product.html', prodcut_dict)



def shoesProduct(request):
    prodcut_dict = {
        'heaading': 'Welcome to Shoes Shop Products',
        'product1' : 'Nike',
        'product2' : 'Puma',
        'product3' : 'Adidas'
        
    }
    return render(request, 'product.html', prodcut_dict)


def homePage(reuquest):
    return render(reuquest, 'index.html')