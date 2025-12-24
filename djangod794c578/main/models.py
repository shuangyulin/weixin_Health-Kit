#coding:utf-8
__author__ = "ila"
from django.db import models

from .model import BaseModel

from datetime import datetime



class yonghu(BaseModel):
    __doc__ = u'''yonghu'''
    __tablename__ = 'yonghu'

    __loginUser__='zhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='zhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    zhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='账号' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    xingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='姓名' )
    xingbie=models.CharField ( max_length=255,null=False, unique=False, verbose_name='性别' )
    shouji=models.CharField ( max_length=255,null=False, unique=False, verbose_name='手机' )
    shenfenzheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='身份证' )
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    '''
    zhanghao=VARCHAR
    mima=VARCHAR
    xingming=VARCHAR
    xingbie=VARCHAR
    shouji=VARCHAR
    shenfenzheng=VARCHAR
    touxiang=Text
    '''
    class Meta:
        db_table = 'yonghu'
        verbose_name = verbose_name_plural = '用户'
class yihurenyuan(BaseModel):
    __doc__ = u'''yihurenyuan'''
    __tablename__ = 'yihurenyuan'

    __loginUser__='yihuzhanghao'


    __authTables__={}
    __authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __loginUserColumn__='yihuzhanghao'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yihuzhanghao=models.CharField ( max_length=255,null=False,unique=True, verbose_name='医护账号' )
    yihuxingming=models.CharField ( max_length=255,null=False, unique=False, verbose_name='医护姓名' )
    mima=models.CharField ( max_length=255,null=False, unique=False, verbose_name='密码' )
    lianxidianhua=models.CharField ( max_length=255, null=True, unique=False, verbose_name='联系电话' )
    zhiwei=models.CharField ( max_length=255,null=False, unique=False, verbose_name='职位' )
    touxiang=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    yiyuanmingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='医院名称' )
    '''
    yihuzhanghao=VARCHAR
    yihuxingming=VARCHAR
    mima=VARCHAR
    lianxidianhua=VARCHAR
    zhiwei=VARCHAR
    touxiang=Text
    yiyuanmingcheng=VARCHAR
    '''
    class Meta:
        db_table = 'yihurenyuan'
        verbose_name = verbose_name_plural = '医护人员'
class yiyuanxinxi(BaseModel):
    __doc__ = u'''yiyuanxinxi'''
    __tablename__ = 'yiyuanxinxi'



    __authTables__={}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yiyuanmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医院名称' )
    yiyuanjibie=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医院级别' )
    yiyuantupian=models.TextField   (  null=True, unique=False, verbose_name='医院图片' )
    chenglishijian=models.DateField   (  null=True, unique=False, verbose_name='成立时间' )
    yiyuandizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医院地址' )
    lianxidianhua=models.CharField ( max_length=255, null=True, unique=False, verbose_name='联系电话' )
    yiyuanjianjie=models.TextField   (  null=True, unique=False, verbose_name='医院简介' )
    '''
    yiyuanmingcheng=VARCHAR
    yiyuanjibie=VARCHAR
    yiyuantupian=Text
    chenglishijian=Date
    yiyuandizhi=VARCHAR
    lianxidianhua=VARCHAR
    yiyuanjianjie=Text
    '''
    class Meta:
        db_table = 'yiyuanxinxi'
        verbose_name = verbose_name_plural = '医院信息'
class yimiaoxinxi(BaseModel):
    __doc__ = u'''yimiaoxinxi'''
    __tablename__ = 'yimiaoxinxi'



    __authTables__={'yihuzhanghao':'yihurenyuan',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yimiaomingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='疫苗名称' )
    yimiaoleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='疫苗类型' )
    yimiaotupian=models.TextField   (  null=True, unique=False, verbose_name='疫苗图片' )
    shiyongnianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='适用年龄' )
    yimiaoshuliang=models.IntegerField  (  null=True, unique=False, verbose_name='疫苗数量' )
    chanpinguige=models.CharField ( max_length=255, null=True, unique=False, verbose_name='产品规格' )
    feiyong=models.IntegerField  ( null=False, unique=False, verbose_name='费用' )
    yimiaojieshao=models.TextField   (  null=True, unique=False, verbose_name='疫苗介绍' )
    zhuyishixiang=models.CharField ( max_length=255, null=True, unique=False, verbose_name='注意事项' )
    jiezhongdizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='接种地址' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    yihuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护姓名' )
    yiyuanmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医院名称' )
    discussnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='评论数' )
    storeupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='收藏数' )
    '''
    yimiaomingcheng=VARCHAR
    yimiaoleixing=VARCHAR
    yimiaotupian=Text
    shiyongnianling=VARCHAR
    yimiaoshuliang=Integer
    chanpinguige=VARCHAR
    feiyong=Integer
    yimiaojieshao=Text
    zhuyishixiang=VARCHAR
    jiezhongdizhi=VARCHAR
    yihuzhanghao=VARCHAR
    yihuxingming=VARCHAR
    yiyuanmingcheng=VARCHAR
    discussnum=Integer
    storeupnum=Integer
    '''
    class Meta:
        db_table = 'yimiaoxinxi'
        verbose_name = verbose_name_plural = '疫苗信息'
class yimiaoyuyue(BaseModel):
    __doc__ = u'''yimiaoyuyue'''
    __tablename__ = 'yimiaoyuyue'



    __authTables__={'yihuzhanghao':'yihurenyuan','zhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yuyuehao=models.CharField ( max_length=255, null=True,unique=True, verbose_name='预约号' )
    jiezhongcishu=models.CharField ( max_length=255,null=False, unique=False, verbose_name='接种次数' )
    yimiaomingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='疫苗名称' )
    yimiaoleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='疫苗类型' )
    yimiaotupian=models.TextField   ( null=False, unique=False, verbose_name='疫苗图片' )
    shiyongnianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='适用年龄' )
    yimiaoshuliang=models.IntegerField  ( null=False, unique=False, verbose_name='疫苗数量' )
    chanpinguige=models.CharField ( max_length=255, null=True, unique=False, verbose_name='产品规格' )
    feiyong=models.IntegerField  ( null=False, unique=False, verbose_name='费用' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    jiezhongdizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='接种地址' )
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    shenfenzheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='身份证' )
    dengjishijian=models.DateTimeField  (  null=True, unique=False, verbose_name='登记时间' )
    zhuangtai=models.CharField ( max_length=255,null=False, unique=False, verbose_name='状态' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    ispay=models.CharField ( max_length=255, null=True, unique=False,default='未支付', verbose_name='是否支付' )
    '''
    yuyuehao=VARCHAR
    jiezhongcishu=VARCHAR
    yimiaomingcheng=VARCHAR
    yimiaoleixing=VARCHAR
    yimiaotupian=Text
    shiyongnianling=VARCHAR
    yimiaoshuliang=Integer
    chanpinguige=VARCHAR
    feiyong=Integer
    yihuzhanghao=VARCHAR
    jiezhongdizhi=VARCHAR
    zhanghao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    shenfenzheng=VARCHAR
    dengjishijian=DateTime
    zhuangtai=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    ispay=VARCHAR
    '''
    class Meta:
        db_table = 'yimiaoyuyue'
        verbose_name = verbose_name_plural = '疫苗预约'
class jiezhongjilu(BaseModel):
    __doc__ = u'''jiezhongjilu'''
    __tablename__ = 'jiezhongjilu'



    __authTables__={'yihuzhanghao':'yihurenyuan','zhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yuyuehao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='预约号' )
    jiezhongcishu=models.CharField ( max_length=255,null=False, unique=False, verbose_name='接种次数' )
    yimiaomingcheng=models.CharField ( max_length=255,null=False, unique=False, verbose_name='疫苗名称' )
    yimiaoleixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='疫苗类型' )
    yimiaotupian=models.TextField   ( null=False, unique=False, verbose_name='疫苗图片' )
    shiyongnianling=models.CharField ( max_length=255, null=True, unique=False, verbose_name='适用年龄' )
    yimiaoshuliang=models.IntegerField  ( null=False, unique=False, verbose_name='疫苗数量' )
    chanpinguige=models.CharField ( max_length=255, null=True, unique=False, verbose_name='产品规格' )
    feiyong=models.IntegerField  ( null=False, unique=False, verbose_name='费用' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    jiezhongdizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='接种地址' )
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    shenfenzheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='身份证' )
    jiezhongriqi=models.DateTimeField  (  null=True, unique=False, verbose_name='接种日期' )
    dengjishijian=models.DateTimeField  (  null=True, unique=False, verbose_name='登记时间' )
    beizhu=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    '''
    yuyuehao=VARCHAR
    jiezhongcishu=VARCHAR
    yimiaomingcheng=VARCHAR
    yimiaoleixing=VARCHAR
    yimiaotupian=Text
    shiyongnianling=VARCHAR
    yimiaoshuliang=Integer
    chanpinguige=VARCHAR
    feiyong=Integer
    yihuzhanghao=VARCHAR
    jiezhongdizhi=VARCHAR
    zhanghao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    shenfenzheng=VARCHAR
    jiezhongriqi=DateTime
    dengjishijian=DateTime
    beizhu=VARCHAR
    '''
    class Meta:
        db_table = 'jiezhongjilu'
        verbose_name = verbose_name_plural = '接种记录'
class hesuanjiance(BaseModel):
    __doc__ = u'''hesuanjiance'''
    __tablename__ = 'hesuanjiance'



    __authTables__={'yihuzhanghao':'yihurenyuan',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    jiancemingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='检测名称' )
    jiancedianweizhi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='检测点位置' )
    keyueshiduan=models.CharField ( max_length=255, null=True, unique=False, verbose_name='可约时段' )
    fengmiantupian=models.TextField   (  null=True, unique=False, verbose_name='封面图片' )
    jiancefeiyong=models.IntegerField  (  null=True, unique=False, verbose_name='检测费用' )
    yihuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护姓名' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    lianxidianhua=models.CharField ( max_length=255, null=True, unique=False, verbose_name='联系电话' )
    yiyuanmingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医院名称' )
    xiangqingshuoming=models.TextField   (  null=True, unique=False, verbose_name='详情说明' )
    renshu=models.IntegerField  (  null=True, unique=False, verbose_name='可预约人数' )
    discussnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='评论数' )
    storeupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='收藏数' )
    '''
    jiancemingcheng=VARCHAR
    jiancedianweizhi=VARCHAR
    keyueshiduan=VARCHAR
    fengmiantupian=Text
    jiancefeiyong=Integer
    yihuxingming=VARCHAR
    yihuzhanghao=VARCHAR
    lianxidianhua=VARCHAR
    yiyuanmingcheng=VARCHAR
    xiangqingshuoming=Text
    renshu=Integer
    discussnum=Integer
    storeupnum=Integer
    '''
    class Meta:
        db_table = 'hesuanjiance'
        verbose_name = verbose_name_plural = '核酸检测'
class jianceyuyue(BaseModel):
    __doc__ = u'''jianceyuyue'''
    __tablename__ = 'jianceyuyue'



    __authTables__={'yihuzhanghao':'yihurenyuan','zhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='是'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    yuyuedanhao=models.CharField ( max_length=255, null=True,unique=True, verbose_name='预约单号' )
    jiancemingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='检测名称' )
    jiancefangshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='检测方式' )
    fengmiantupian=models.TextField   (  null=True, unique=False, verbose_name='封面图片' )
    yihuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护姓名' )
    jiancefeiyong=models.FloatField   (  null=True, unique=False, verbose_name='检测费用' )
    renshu=models.IntegerField  ( null=False, unique=False, verbose_name='预约人数' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    lianxidianhua=models.CharField ( max_length=255, null=True, unique=False, verbose_name='联系电话' )
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    shenfenzheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='身份证' )
    yuyueshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='预约时间' )
    dengjishijian=models.DateTimeField  (  null=True, unique=False, verbose_name='登记时间' )
    zhuangtai=models.CharField ( max_length=255,null=False, unique=False, verbose_name='状态' )
    sfsh=models.CharField ( max_length=255, null=True, unique=False,default='待审核', verbose_name='是否审核' )
    shhf=models.TextField   (  null=True, unique=False, verbose_name='审核回复' )
    ispay=models.CharField ( max_length=255, null=True, unique=False,default='未支付', verbose_name='是否支付' )
    '''
    yuyuedanhao=VARCHAR
    jiancemingcheng=VARCHAR
    jiancefangshi=VARCHAR
    fengmiantupian=Text
    yihuxingming=VARCHAR
    jiancefeiyong=Float
    renshu=Integer
    yihuzhanghao=VARCHAR
    lianxidianhua=VARCHAR
    zhanghao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    shenfenzheng=VARCHAR
    yuyueshijian=DateTime
    dengjishijian=DateTime
    zhuangtai=VARCHAR
    sfsh=VARCHAR
    shhf=Text
    ispay=VARCHAR
    '''
    class Meta:
        db_table = 'jianceyuyue'
        verbose_name = verbose_name_plural = '检测预约'
class hesuanjieguo(BaseModel):
    __doc__ = u'''hesuanjieguo'''
    __tablename__ = 'hesuanjieguo'



    __authTables__={'yihuzhanghao':'yihurenyuan','zhanghao':'yonghu',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    jiancemingcheng=models.CharField ( max_length=255, null=True, unique=False, verbose_name='检测名称' )
    jiancefangshi=models.CharField ( max_length=255, null=True, unique=False, verbose_name='检测方式' )
    fengmiantupian=models.TextField   (  null=True, unique=False, verbose_name='封面图片' )
    baogaofujian=models.TextField   (  null=True, unique=False, verbose_name='报告附件' )
    jiancejieguo=models.CharField ( max_length=255,null=False, unique=False, verbose_name='检测结果' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    yihuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护姓名' )
    jianceshijian=models.DateField   (  null=True, unique=False, verbose_name='检测时间' )
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    dengjishijian=models.DateTimeField  (  null=True, unique=False, verbose_name='登记时间' )
    '''
    jiancemingcheng=VARCHAR
    jiancefangshi=VARCHAR
    fengmiantupian=Text
    baogaofujian=Text
    jiancejieguo=VARCHAR
    yihuzhanghao=VARCHAR
    yihuxingming=VARCHAR
    jianceshijian=Date
    zhanghao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    dengjishijian=DateTime
    '''
    class Meta:
        db_table = 'hesuanjieguo'
        verbose_name = verbose_name_plural = '核酸结果'
class tixingxinxi(BaseModel):
    __doc__ = u'''tixingxinxi'''
    __tablename__ = 'tixingxinxi'



    __authTables__={'zhanghao':'yonghu','yihuzhanghao':'yihurenyuan',}
    __authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段
    __sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面，包含”是否审核”和”审核回复”，点击确定调用update接口，修改sfsh和sfhf两个字段。
    __authSeparate__='否'#后台列表权限
    __thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    __foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    __foreEndList__='是'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
    __isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    biaoti=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题' )
    leixing=models.CharField ( max_length=255,null=False, unique=False, verbose_name='类型' )
    tupian=models.TextField   (  null=True, unique=False, verbose_name='图片' )
    tixingneirong=models.TextField   (  null=True, unique=False, verbose_name='提醒内容' )
    tixingshijian=models.DateTimeField  (  null=True, unique=False, verbose_name='提醒时间' )
    zhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='账号' )
    xingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='姓名' )
    shouji=models.CharField ( max_length=255, null=True, unique=False, verbose_name='手机' )
    yihuzhanghao=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护账号' )
    yihuxingming=models.CharField ( max_length=255, null=True, unique=False, verbose_name='医护姓名' )
    '''
    biaoti=VARCHAR
    leixing=VARCHAR
    tupian=Text
    tixingneirong=Text
    tixingshijian=DateTime
    zhanghao=VARCHAR
    xingming=VARCHAR
    shouji=VARCHAR
    yihuzhanghao=VARCHAR
    yihuxingming=VARCHAR
    '''
    class Meta:
        db_table = 'tixingxinxi'
        verbose_name = verbose_name_plural = '提醒信息'
class forum(BaseModel):
    __doc__ = u'''forum'''
    __tablename__ = 'forum'



    __authTables__={}
    __foreEndListAuth__='是'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255, null=True, unique=False, verbose_name='帖子标题' )
    content=models.TextField   ( null=False, unique=False, verbose_name='帖子内容' )
    parentid=models.BigIntegerField  (  null=True, unique=False, verbose_name='父节点id' )
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    username=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名' )
    avatarurl=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    isdone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='状态' )
    istop=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否置顶' )
    toptime=models.DateTimeField  (  null=True, unique=False, verbose_name='置顶时间' )
    typename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='分类名称' )
    cover=models.TextField   (  null=True, unique=False, verbose_name='封面' )
    isanon=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否匿名(1:是,0:否)' )
    delflag=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='是否删除(1:是,0:否)' )
    '''
    title=VARCHAR
    content=Text
    parentid=BigInteger
    userid=BigInteger
    username=VARCHAR
    avatarurl=Text
    isdone=VARCHAR
    istop=Integer
    toptime=DateTime
    typename=VARCHAR
    cover=Text
    isanon=Integer
    delflag=Integer
    '''
    class Meta:
        db_table = 'forum'
        verbose_name = verbose_name_plural = '交流论坛'
class forumtype(BaseModel):
    __doc__ = u'''forumtype'''
    __tablename__ = 'forumtype'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    typename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='分类名称' )
    '''
    typename=VARCHAR
    '''
    class Meta:
        db_table = 'forumtype'
        verbose_name = verbose_name_plural = '交流论坛类型'
class forumreport(BaseModel):
    __doc__ = u'''forumreport'''
    __tablename__ = 'forumreport'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    forumid=models.BigIntegerField  (  null=True, unique=False, verbose_name='论坛id' )
    title=models.CharField ( max_length=255, null=True, unique=False, verbose_name='帖子标题' )
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='举报用户id' )
    username=models.CharField ( max_length=255, null=True, unique=False, verbose_name='举报用户名' )
    reporteduserid=models.BigIntegerField  ( null=False, unique=False, verbose_name='被举报用户id' )
    reportedusername=models.CharField ( max_length=255, null=True, unique=False, verbose_name='被举报用户名' )
    reason=models.TextField   ( null=False, unique=False, verbose_name='举报原因' )
    picture=models.TextField   (  null=True, unique=False, verbose_name='图片补充' )
    handleadvise=models.TextField   (  null=True, unique=False, verbose_name='处理建议' )
    status=models.CharField ( max_length=255, null=True, unique=False,default='处理中', verbose_name='状态' )
    reporttype=models.CharField ( max_length=255, null=True, unique=False,default='主题帖举报', verbose_name='举报类型' )
    '''
    forumid=BigInteger
    title=VARCHAR
    userid=BigInteger
    username=VARCHAR
    reporteduserid=BigInteger
    reportedusername=VARCHAR
    reason=Text
    picture=Text
    handleadvise=Text
    status=VARCHAR
    reporttype=VARCHAR
    '''
    class Meta:
        db_table = 'forumreport'
        verbose_name = verbose_name_plural = '交流论坛举报'
class newstype(BaseModel):
    __doc__ = u'''newstype'''
    __tablename__ = 'newstype'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    typename=models.CharField ( max_length=255,null=False, unique=False, verbose_name='分类名称' )
    '''
    typename=VARCHAR
    '''
    class Meta:
        db_table = 'newstype'
        verbose_name = verbose_name_plural = '新闻资讯分类'
class news(BaseModel):
    __doc__ = u'''news'''
    __tablename__ = 'news'



    __authTables__={}
    __thumbsUp__='是'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
    __intelRecom__='是'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
    __browseClick__='是'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='标题' )
    introduction=models.TextField   (  null=True, unique=False, verbose_name='简介' )
    typename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='分类名称' )
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='发布人' )
    headportrait=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    clicknum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='点击次数' )
    clicktime=models.DateTimeField  (auto_now=True,  null=True, unique=False, verbose_name='最近点击时间' )
    thumbsupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='赞' )
    crazilynum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='踩' )
    storeupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='收藏数' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='图片' )
    content=models.TextField   ( null=False, unique=False, verbose_name='内容' )
    '''
    title=VARCHAR
    introduction=Text
    typename=VARCHAR
    name=VARCHAR
    headportrait=Text
    clicknum=Integer
    clicktime=DateTime
    thumbsupnum=Integer
    crazilynum=Integer
    storeupnum=Integer
    picture=Text
    content=Text
    '''
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = '新闻资讯'
class storeup(BaseModel):
    __doc__ = u'''storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authSeparate__='是'#后台列表权限
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    refid=models.BigIntegerField  (  null=True, unique=False, verbose_name='商品id' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='表名' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='名称' )
    picture=models.TextField   (  null=True, unique=False, verbose_name='图片' )
    type=models.CharField ( max_length=255, null=True, unique=False,default='1', verbose_name='类型' )
    inteltype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='推荐类型' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='备注' )
    '''
    userid=BigInteger
    refid=BigInteger
    tablename=VARCHAR
    name=VARCHAR
    picture=Text
    type=VARCHAR
    inteltype=VARCHAR
    remark=VARCHAR
    '''
    class Meta:
        db_table = 'storeup'
        verbose_name = verbose_name_plural = '收藏表'
class discussyimiaoxinxi(BaseModel):
    __doc__ = u'''discussyimiaoxinxi'''
    __tablename__ = 'discussyimiaoxinxi'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    refid=models.BigIntegerField  ( null=False, unique=False, verbose_name='关联表id' )
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    avatarurl=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    nickname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名' )
    content=models.TextField   ( null=False, unique=False, verbose_name='评论内容' )
    reply=models.TextField   (  null=True, unique=False, verbose_name='回复内容' )
    thumbsupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='赞' )
    crazilynum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='踩' )
    istop=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='置顶(1:置顶,0:非置顶)' )
    tuserids=models.TextField   (  null=True, unique=False, verbose_name='赞用户ids' )
    cuserids=models.TextField   (  null=True, unique=False, verbose_name='踩用户ids' )
    '''
    refid=BigInteger
    userid=BigInteger
    avatarurl=Text
    nickname=VARCHAR
    content=Text
    reply=Text
    thumbsupnum=Integer
    crazilynum=Integer
    istop=Integer
    tuserids=Text
    cuserids=Text
    '''
    class Meta:
        db_table = 'discussyimiaoxinxi'
        verbose_name = verbose_name_plural = '疫苗信息评论表'
class discusshesuanjiance(BaseModel):
    __doc__ = u'''discusshesuanjiance'''
    __tablename__ = 'discusshesuanjiance'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'创建时间')
    refid=models.BigIntegerField  ( null=False, unique=False, verbose_name='关联表id' )
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='用户id' )
    avatarurl=models.TextField   (  null=True, unique=False, verbose_name='头像' )
    nickname=models.CharField ( max_length=255, null=True, unique=False, verbose_name='用户名' )
    content=models.TextField   ( null=False, unique=False, verbose_name='评论内容' )
    reply=models.TextField   (  null=True, unique=False, verbose_name='回复内容' )
    thumbsupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='赞' )
    crazilynum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='踩' )
    istop=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='置顶(1:置顶,0:非置顶)' )
    tuserids=models.TextField   (  null=True, unique=False, verbose_name='赞用户ids' )
    cuserids=models.TextField   (  null=True, unique=False, verbose_name='踩用户ids' )
    '''
    refid=BigInteger
    userid=BigInteger
    avatarurl=Text
    nickname=VARCHAR
    content=Text
    reply=Text
    thumbsupnum=Integer
    crazilynum=Integer
    istop=Integer
    tuserids=Text
    cuserids=Text
    '''
    class Meta:
        db_table = 'discusshesuanjiance'
        verbose_name = verbose_name_plural = '核酸检测评论表'
