Hello！这里是 Azur冰弦（AzurIce），一个热爱音乐、动漫、代码和游戏的二次元🥰

是的，没错，我又双叒叕换了博客框架，这次是正在实验中的 [AzurIce/notist](https://github.com/Azurice/notist) 的 notist-ssg 部分，属于一套完整文档 IR 与扩展系统还有相关工具链的一个小部分。

之前是基于 `build.rs` 和 [sycamore-rs/sycamore](https://github.com/sycamore-rs/sycamore) 手搓的。简单来说就是用 `build.rs` 解析文件（比如 `.md` 以及 `.typ`）然后 codegen 到 sycamore 的 Rust 代码。当时本来想用 [getzola/zola](https://github.com/getzola/zola) 来着，但是我发现它的模板系统比较麻烦，而且一堆的配置也对写东西侵入性比较强，所以就自己写了这个。

但是问题在于，seo 需要 ssg/ssr，且首屏时间等优化也是 ssg/ssr 更好，同时 markdown 局限性太大了。

所以写了 notist！
统一 IR，前后端无关，以及基于 `.not` —— 以文档内容和函数为一等值的静态类型语言的扩展！

因为是拿来放一堆文章笔记的，所以叫它「池」，又因为喜欢蓝色，所以叫它「青池」，这里是仓库 [AzurIce/aoike-ssg](https://github.com/AzurIce/aoike-ssg)，不过目前还非常的 experimental。

细数一路来用的框架 Wordpress -> Hexo -> Hugo -> Typecho -> Mkdocs -> 手搓 Mkdocs -> zola -> 手搓 zola -> aoike -> \notist/ 折腾过来，看来生命在于折腾。

---

如果发现问题欢迎来给我提 Issue 和 PR！

当然，本站也接入了 Giscus 评论系统，有什么想法都可以在页面最下面灌水🥳

如果想认识我/扩列的话欢迎联系我w~（超级社恐阴暗逼）。

TODO: 把上面的提到的几个工具/技术加上链接
~~现在不加是因为我是懒逼~~
