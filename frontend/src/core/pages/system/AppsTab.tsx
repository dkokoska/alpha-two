import React from "react";
import type { CredenzaThemeId } from "../../themes";
import type { RegisteredAppMeta } from "../../types";

interface AppsTabProps {
  registeredApps: RegisteredAppMeta[];
  enabledApps: Record<string, boolean>;
  enabledAppCount: number;
  onToggleApp: (appId: string) => void;
  uiTheme: CredenzaThemeId;
  savedUiTheme: CredenzaThemeId;
  onSelectUiTheme: (theme: CredenzaThemeId) => void;
}

export const AppsTab: React.FC<AppsTabProps> = () => null;
