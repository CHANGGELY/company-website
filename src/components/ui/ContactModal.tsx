import { motion, AnimatePresence } from "framer-motion";
import { X } from "lucide-react";

interface ContactModalProps {
    isOpen: boolean;
    onClose: () => void;
}

export function ContactModal({ isOpen, onClose }: ContactModalProps) {
    return (
        <AnimatePresence>
            {isOpen && (
                <>
                    {/* Backdrop */}
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        onClick={onClose}
                        className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50"
                    />

                    {/* Modal */}
                    <motion.div
                        initial={{ opacity: 0, scale: 0.9, y: 20 }}
                        animate={{ opacity: 1, scale: 1, y: 0 }}
                        exit={{ opacity: 0, scale: 0.9, y: 20 }}
                        transition={{ type: "spring", duration: 0.5 }}
                        className="fixed left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 z-50 w-[90%] max-w-sm"
                    >
                        <div className="bg-white rounded-3xl p-6 shadow-2xl relative">
                            {/* Close Button */}
                            <button
                                onClick={onClose}
                                className="absolute top-4 right-4 w-8 h-8 rounded-full bg-black/5 flex items-center justify-center hover:bg-black/10 transition-colors"
                            >
                                <X className="w-4 h-4 text-black/60" />
                            </button>

                            {/* Content */}
                            <div className="text-center">
                                <h3 className="text-xl font-bold text-black mb-2">
                                    扫码添加客服微信
                                </h3>
                                <p className="text-black/60 text-sm mb-4">
                                    一句话描述你的交易想法，我们来评估
                                </p>

                                {/* QR Code */}
                                <div className="bg-white rounded-2xl p-2 inline-block shadow-lg">
                                    <img
                                        src="./wechat-qr.jpg"
                                        alt="微信二维码"
                                        className="w-64 h-auto rounded-xl"
                                    />
                                </div>

                                <p className="text-black/40 text-xs mt-4">
                                    工作时间：周一至周五 9:00-18:00
                                </p>
                            </div>
                        </div>
                    </motion.div>
                </>
            )}
        </AnimatePresence>
    );
}
