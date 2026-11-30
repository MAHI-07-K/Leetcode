class Cashier {
    int n,discount,count=0;
    unordered_map<int,int>products_prices;
public:
    Cashier(int n, int discount, vector<int>& products, vector<int>& prices) {
        this->n=n;
        this->discount=discount;
        for(int i=0;i<products.size();i++){
            products_prices[products[i]]=prices[i];
        }
    }
    
    double getBill(const vector<int> & product, const vector<int> & amount) {
        count++;
        double bill=0.0;
        for(int i=0;i<product.size();i++){
            bill+=products_prices[product[i]]*amount[i];
        }
        if(n==count){
            bill*=((100-discount)/100.0);
            count=0;
        }
        return bill;
    }
};

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier* obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj->getBill(product,amount);
 */