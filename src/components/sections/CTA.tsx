import { useState } from "react";
import { MoveRight, MessageCircle } from "lucide-react";
import { ContactModal } from "@/components/ui/ContactModal";

export function CTA() {
    const [isModalOpen, setIsModalOpen] = useState(false);

    return (
        <>
            <section id="contact" className="py-32 bg-white text-black text-center">
                <div className="container mx-auto px-4 max-w-3xl">
                    <h2 className="text-4xl md:text-5xl font-bold mb-8 tracking-tight">
                        验证一个想法，<br />可能帮你省下几百万学费
                    </h2>
                    <p className="text-xl text-black/60 mb-12">
                        别再猜了。新人首单只要 <strong className="text-black">1 折起</strong>，把你的"灵光一闪"发给我们评估一下吧。
                    </p>

                    <div className="flex flex-col items-center gap-4">
                        <button
                            onClick={() => setIsModalOpen(true)}
                            className="h-16 px-10 rounded-full bg-black text-white text-xl font-bold flex items-center gap-3 hover:scale-105 transition-transform shadow-2xl hover:shadow-xl cursor-pointer"
                        >
                            <MessageCircle className="w-6 h-6" />
                            私信客服：一句话描述你的想法
                            <MoveRight className="w-6 h-6" />
                        </button>
                        <p className="text-sm text-black/40 mt-4">
                            例如："突破前高就做多，回撤到5%就止损，帮我看看这能不能赚钱"
                        </p>
                    </div>
                </div>
            </section>

            <ContactModal isOpen={isModalOpen} onClose={() => setIsModalOpen(false)} />
        </>
    );
}
