import { motion } from "framer-motion";
import { FileCode, FileSpreadsheet, ScrollText } from "lucide-react";

const deliverables = [
    {
        icon: ScrollText,
        title: "策略规则说明书",
        desc: "把你的想法翻译成能执行的代码逻辑，不再模棱两可。"
    },
    {
        icon: FileSpreadsheet,
        title: "回测结论报告",
        desc: "像体检报告一样详细。告诉你这策略在历史上到底有没有用。",
        highlight: true
    },
    {
        icon: FileCode,
        title: "100% 源码交付",
        desc: "我们教会你使用，你以后可以拿这套代码继续验证新想法。"
    }
];

export function Deliverables() {
    return (
        <section id="deliverables" className="py-24 bg-black text-white">
            <div className="container mx-auto px-4">
                <h2 className="text-3xl md:text-4xl font-bold mb-16 text-center">在这里，你买到的是“闭环”</h2>

                <div className="grid md:grid-cols-3 gap-8">
                    {deliverables.map((item, idx) => (
                        <motion.div
                            key={idx}
                            initial={{ opacity: 0, y: 20 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: idx * 0.1 }}
                            className={`p-8 rounded-2xl border ${item.highlight ? 'bg-white/10 border-white/20' : 'bg-neutral-900/50 border-white/5'} text-center`}
                        >
                            <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-white/10 mb-6 text-white">
                                <item.icon className="w-8 h-8" />
                            </div>
                            <h3 className="text-xl font-bold mb-4">{item.title}</h3>
                            <p className="text-white/60 leading-relaxed">{item.desc}</p>
                        </motion.div>
                    ))}
                </div>
            </div>
        </section>
    );
}
