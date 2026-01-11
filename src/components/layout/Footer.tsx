export function Footer() {
    return (
        <footer className="border-t border-white/10 bg-black py-12 text-center text-white/40">
            <div className="container mx-auto px-4">
                <div className="flex items-center justify-center gap-3 mb-4">
                    <img
                        src="./logo/icon-c.svg"
                        alt="嘉明电化"
                        className="h-6 w-6 invert opacity-70"
                    />
                    <span className="text-white/70 font-medium">杭州嘉明电化科技有限公司</span>
                </div>
                <p>© {new Date().getFullYear()} Hangzhou Jiaming Dianhua Technology Co., Ltd. All rights reserved.</p>
                <p className="mt-2 text-sm">交易有风险，入市需谨慎。回测数据不代表未来收益。</p>
            </div>
        </footer>
    );
}
