// #include<bits/stdc++.h>
using namespace std;
 
const int MAXN=2e5+1;
const int V=(1<<30)-1;
 
int tr[MAXN*4],a[MAXN],lazy[MAXN*4],n,m;
 
struct node{
	int l,r,q;
};
 
vector<node> v;
 
void pushup(int p){
	tr[p]=tr[p*2]&tr[p*2+1];
}
 
void pushdown(int p){
	if(lazy[p]==0)return;
	tr[p*2]|=lazy[p];
	tr[p*2+1]|=lazy[p];
	lazy[p*2]|=lazy[p];
	lazy[p*2+1]|=lazy[p];
	lazy[p]=0;
}
 
int query(int p,int l,int r,int ql,int qr){
	if(ql<=l&&r<=qr)return tr[p];
	pushdown(p);
	int mid=(l+r)>>1;
	int ans=V;
	if(ql<=mid)ans&=query(p*2,l,mid,ql,qr);
	if(qr>mid)ans&=query(p*2+1,mid+1,r,ql,qr);
	return ans;
}
 
void update(int p,int l,int r,int ql,int qr,int x){
	if(ql<=l&&r<=qr){
		tr[p]|=x;
		lazy[p]|=x;
		return;
	}
	pushdown(p);
	int mid=(l+r)>>1;
	if(ql<=mid)update(p*2,l,mid,ql,qr,x);
	if(qr>mid)update(p*2+1,mid+1,r,ql,qr,x);
	pushup(p);
}
 
void cal(int p,int l,int r){
	if(l==r){
		a[l]=tr[p];
		return;
	}
	pushdown(p);
	int mid=(l+r)>>1;
	cal(p*2,l,mid);
	cal(p*2+1,mid+1,r);
}
 
int main(){
	cin >> n;
	for(int i=1;i<=n;i++){
		cin >> a[i];     
		cin >> l >> r >> q;
		v.push_back({l,r,q});
		update(1,1,n,l,r,q);
	}
	for(auto x:v){
		if(query(1,1,n,x.l,x.r)!=x.q){
			cout << "NO";
			return 0;
		}
	}
	cout << "YES" << endl;
	cal(1,1,n);
	for(int i=1;i<=n;i++){
		cout << a[i] << ' ';
	}
	return 0;
}