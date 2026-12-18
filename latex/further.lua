-- Turn ::: further ::: blocks into a LaTeX box (PDF); HTML keeps the div and
-- its class, which css/guide.css styles.
function Div(el)
  if el.classes:includes("further") and FORMAT:match("latex") then
    local blocks = { pandoc.RawBlock("latex", "\\begin{nekfurther}") }
    for _, b in ipairs(el.content) do table.insert(blocks, b) end
    table.insert(blocks, pandoc.RawBlock("latex", "\\end{nekfurther}"))
    return blocks
  end
end
