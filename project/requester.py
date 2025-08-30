import requests
#from ipchange import IPChanger

class Requester:
    def __init__(self):
        #self.ip_changer = IPChanger()
        pass

    def get(self, url, **kwargs):
        # Change IP before making the request
        self.ip_changer.change_ip()
        response = requests.get(url, **kwargs)
        return response

    def get_with_headers_list(self, url, headers_list, **kwargs):
        results = []
        for headers in headers_list:
            self.ip_changer.change_ip()
            response = requests.get(url, headers=headers, **kwargs)
            results.append(response)
        return results
    

    def head_jam(self, url):
        #url = "https://www.example.com"
        response = requests.get(url)
        return response.headers
    
    def post(self, url, data=None, json=None, **kwargs):
        self.ip_changer.change_ip()
        response = requests.post(url, data=data, json=json, **kwargs)
        return response
    

if __name__ == "__main__":
    requester = Requester()
    url = "https://httpbin.org/get"
    response = requester.get(url)
    print(response.status_code)
    print(response.text)