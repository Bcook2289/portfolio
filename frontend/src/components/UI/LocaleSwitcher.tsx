"use client"

import { useLocale } from "next-intl";
import { usePathname, useRouter } from "@/i18n/navigation";
import Button from "./Button";

const LocaleSwitcher = () => {

    const locale = useLocale();
    const pathname = usePathname();
    const router = useRouter();

    const switchLocale = locale === "en" ? "jp" : "en";

    return (
        <Button 
            label={locale === "en" ? "JP" : "EN"} 
            className="" 
            onClick={() => router.replace(pathname, { locale: switchLocale })}
            variant="utility"
            />
    )
}

export default LocaleSwitcher;