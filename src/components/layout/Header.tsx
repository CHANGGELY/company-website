export function Header() {
    return (
        <header className="fixed top-0 left-0 right-0 z-50 border-b border-white/10 bg-black/50 backdrop-blur-xl">
            <div className="container mx-auto flex h-16 items-center justify-between px-4">
                <div className="flex items-center gap-3">
                    <img
                        src="./logo/icon-c.svg"
                        alt="嘉明电化"
                        className="h-9 w-9 invert"
                    />
                    <img
                        src="./logo/wordmark.svg"
                        alt="HZcrypquan"
                        className="h-6 invert hidden sm:block"
                    />
                </div>
                <nav className="hidden md:flex items-center gap-6">
                    <a href="#features" className="text-sm font-medium text-white/70 hover:text-white transition-colors">
                        服务流程
                    </a>
                    <a href="#pricing" className="text-sm font-medium text-white/70 hover:text-white transition-colors">
                        价格方案
                    </a>
                    <a href="#faq" className="text-sm font-medium text-white/70 hover:text-white transition-colors">
                        常见问题
                    </a>
                </nav>
            </div>
        </header>
    );
}
