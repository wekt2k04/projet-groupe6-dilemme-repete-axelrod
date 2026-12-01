-- Filtre pandoc du rapport : les emplacements « à compléter » sont rendus en rouge pour qu'aucun n'échappe à la relecture.
function Span(el)
  if el.classes:includes("acompleter") and FORMAT:match("latex") then
    local contenu = { pandoc.RawInline("latex", "\\textcolor{red}{") }
    for _, x in ipairs(el.content) do table.insert(contenu, x) end
    table.insert(contenu, pandoc.RawInline("latex", "}"))
    return contenu
  end
end
