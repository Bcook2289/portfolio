'use client';

import { useTranslations } from "next-intl";
import { useTheme } from "next-themes";
import { useSyncExternalStore } from "react";
import Button from "../UI/Button";

const ThemeSwitcher = () => {
    const { resolvedTheme, setTheme } = useTheme();
    const t = useTranslations("themeSwitch");

    const mounted = useSyncExternalStore(
        () => () => {},
        () => true,
        () => false
    );

    if(!mounted) {
        return null;
    }

    return (
            <Button
                onClick={() => setTheme(resolvedTheme === 'dark' ? 'light' : 'dark')}
                label={resolvedTheme === 'dark' ? t("lightMode") : t("darkMode")}
                className=""
                variant="utility"
            />
    )
}

export default ThemeSwitcher;