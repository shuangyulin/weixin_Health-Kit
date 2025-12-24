const base = {
    get() {
        return {
            url : "http://localhost:8080/djangod794c578/",
            name: "djangod794c578",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/front/h5/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "基于Django的本地健康宝微信小程序系统的设计与实现"
        } 
    }
}
export default base
