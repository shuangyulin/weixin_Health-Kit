import Vue from 'vue';
//配置路由
import VueRouter from 'vue-router'
Vue.use(VueRouter);
//1.创建组件
import Index from '@/views/index'
import Home from '@/views/home'
import Login from '@/views/login'
import NotFound from '@/views/404'
import UpdatePassword from '@/views/update-password'
import pay from '@/views/pay'
import register from '@/views/register'
import center from '@/views/center'
	import news from '@/views/modules/news/list'
	import yiyuanxinxi from '@/views/modules/yiyuanxinxi/list'
	import tixingxinxi from '@/views/modules/tixingxinxi/list'
	import hesuanjieguo from '@/views/modules/hesuanjieguo/list'
	import discussyimiaoxinxi from '@/views/modules/discussyimiaoxinxi/list'
	import storeup from '@/views/modules/storeup/list'
	import yimiaoyuyue from '@/views/modules/yimiaoyuyue/list'
	import jiezhongjilu from '@/views/modules/jiezhongjilu/list'
	import forum from '@/views/modules/forum/list'
	import forumtype from '@/views/modules/forumtype/list'
	import yihurenyuan from '@/views/modules/yihurenyuan/list'
	import yonghu from '@/views/modules/yonghu/list'
	import forumreport from '@/views/modules/forumreport/list'
	import hesuanjiance from '@/views/modules/hesuanjiance/list'
	import discusshesuanjiance from '@/views/modules/discusshesuanjiance/list'
	import jianceyuyue from '@/views/modules/jianceyuyue/list'
	import yimiaoxinxi from '@/views/modules/yimiaoxinxi/list'
	import config from '@/views/modules/config/list'
	import newstype from '@/views/modules/newstype/list'


//2.配置路由   注意：名字
export const routes = [{
	path: '/',
	name: '系统首页',
	component: Index,
	children: [{
		// 这里不设置值，是把main作为默认页面
		path: '/',
		name: '系统首页',
		component: Home,
		meta: {icon:'', title:'center', affix: true}
	}, {
		path: '/updatePassword',
		name: '修改密码',
		component: UpdatePassword,
		meta: {icon:'', title:'updatePassword'}
	}, {
		path: '/pay',
		name: '支付',
		component: pay,
		meta: {icon:'', title:'pay'}
	}, {
		path: '/center',
		name: '个人信息',
		component: center,
		meta: {icon:'', title:'center'}
	}
	,{
		path: '/news',
		name: '新闻资讯',
		component: news
	}
	,{
		path: '/yiyuanxinxi',
		name: '医院信息',
		component: yiyuanxinxi
	}
	,{
		path: '/tixingxinxi',
		name: '提醒信息',
		component: tixingxinxi
	}
	,{
		path: '/hesuanjieguo',
		name: '核酸结果',
		component: hesuanjieguo
	}
	,{
		path: '/discussyimiaoxinxi',
		name: '疫苗信息评论',
		component: discussyimiaoxinxi
	}
	,{
		path: '/storeup',
		name: '我的收藏',
		component: storeup
	}
	,{
		path: '/yimiaoyuyue',
		name: '疫苗预约',
		component: yimiaoyuyue
	}
	,{
		path: '/jiezhongjilu',
		name: '接种记录',
		component: jiezhongjilu
	}
	,{
		path: '/forum',
		name: '交流论坛',
		component: forum
	}
	,{
		path: '/forumtype',
		name: '论坛分类',
		component: forumtype
	}
	,{
		path: '/yihurenyuan',
		name: '医护人员',
		component: yihurenyuan
	}
	,{
		path: '/yonghu',
		name: '用户',
		component: yonghu
	}
	,{
		path: '/forumreport',
		name: '举报记录',
		component: forumreport
	}
	,{
		path: '/hesuanjiance',
		name: '核酸检测',
		component: hesuanjiance
	}
	,{
		path: '/discusshesuanjiance',
		name: '核酸检测评论',
		component: discusshesuanjiance
	}
	,{
		path: '/jianceyuyue',
		name: '检测预约',
		component: jianceyuyue
	}
	,{
		path: '/yimiaoxinxi',
		name: '疫苗信息',
		component: yimiaoxinxi
	}
	,{
		path: '/config',
		name: '轮播图管理',
		component: config
	}
	,{
		path: '/newstype',
		name: '新闻资讯分类',
		component: newstype
	}
	]
	},
	{
		path: '/login',
		name: 'login',
		component: Login,
		meta: {icon:'', title:'login'}
	},
	{
		path: '/register',
		name: 'register',
		component: register,
		meta: {icon:'', title:'register'}
	},
	{
		path: '*',
		component: NotFound
	}
]
//3.实例化VueRouter  注意：名字
const router = new VueRouter({
	mode: 'hash',
	/*hash模式改为history*/
	routes // （缩写）相当于 routes: routes
})
const originalPush = VueRouter.prototype.push
//修改原型对象中的push方法
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}
export default router;
